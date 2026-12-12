"""Exercise OnlineQueries' terminal reply cleanup against a local HTTP server."""
from pathlib import Path
import os
import shlex
import subprocess
import tempfile
import sys

review = Path(__file__).resolve().parents[2]
source = Path(os.environ.get("STELLARIUM_SOURCE_DIR", review.parent / "stellarium-bugfix"))
queries = source / "plugins/OnlineQueries/src/OnlineQueries.cpp"


def extract_function(text, name):
    start = text.index(f"void OnlineQueries::{name}()")
    brace = text.index("{", start)
    depth = 0
    for end in range(brace, len(text)):
        if text[end] == "{":
            depth += 1
        elif text[end] == "}":
            depth -= 1
            if depth == 0:
                return text[start:end + 1].replace(f"OnlineQueries::{name}", f"OnlineQueriesHarness::{name}").replace("&OnlineQueries::", "&OnlineQueriesHarness::")
    raise RuntimeError(f"unterminated function: {name}")


query_source = queries.read_text()
handler = extract_function(query_source, "onHipQueryStatusChanged")
aavso_handler = extract_function(query_source, "onAavsoHipQueryStatusChanged")
expect_leak = "--expect-leak" in sys.argv
harness_cpp = r'''#include "HipOnlineQuery.hpp"
#include "StelTranslator.hpp"
#include <QCoreApplication>
#include <QEventLoop>
#include <QNetworkReply>
#include <QTcpServer>
#include <QTcpSocket>
#include <QTimer>
#include <QUrl>
#include <QXmlStreamReader>
#include <QDebug>
#include <cstdio>

StelTranslator* StelTranslator::globalTranslator = nullptr;
QString StelTranslator::qtranslate(const QString& text, const QString&) const { return text; }

class OnlineQueriesHarness : public QObject
{
public:
    HipOnlineReply *hipOnlineReply = nullptr;
    QString output;
    QString aavsoOidUrl;
    void setEnabled(bool) {}
    void setOutputHtml(const QString& html) { output = html; }
    void setOutputUrl(const QUrl&) {}
    void onHipQueryStatusChanged();
    void onAavsoHipQueryStatusChanged();
};
''' + handler + "\n" + aavso_handler + r'''

static bool runCase(HipOnlineQuery& query, QTcpServer& server, OnlineQueriesHarness& harness, bool failResponse, bool aavso)
{
    QObject::connect(&server, &QTcpServer::newConnection, &server, [&server, failResponse]() {
        QTcpSocket *socket = server.nextPendingConnection();
        QObject::connect(socket, &QTcpSocket::readyRead, socket, [socket, failResponse]() {
            socket->readAll();
            const QByteArray response = failResponse
                ? QByteArray("HTTP/1.1 500 Error\r\nContent-Length: 0\r\nConnection: close\r\n\r\n")
                : QByteArray("HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: close\r\n\r\nok");
            socket->write(response);
            socket->disconnectFromHost();
        });
    });

    const QString url = QString("http://127.0.0.1:") + QString::number(server.serverPort()) + "/test?hip=%1";
    harness.hipOnlineReply = query.lookup(url, 1);
    HipOnlineReply *const reply = harness.hipOnlineReply;
    bool terminalObserved = false;
    QObject::connect(reply, &HipOnlineReply::statusChanged, &harness, [&]() {
        if (aavso) harness.onAavsoHipQueryStatusChanged();
        else harness.onHipQueryStatusChanged();
    });
    QEventLoop loop;
    QObject::connect(reply, &HipOnlineReply::statusChanged, &loop, [&]() {
        if (reply->getCurrentStatus() != HipOnlineReply::HipQueryQuerying) {
            terminalObserved = true;
            QTimer::singleShot(20, &loop, &QEventLoop::quit);
        }
    });
    QTimer::singleShot(3000, &loop, &QEventLoop::quit);
    loop.exec();
    QCoreApplication::sendPostedEvents(nullptr, QEvent::DeferredDelete);
    QCoreApplication::processEvents();
    const int liveReplies = query.findChildren<QNetworkReply*>().size();
    const bool leaked = harness.hipOnlineReply != nullptr || liveReplies != 0;
    std::printf("%s %s response: terminal=%s, retained pointer=%s, live network replies=%d\n",
                aavso ? "AAVSO" : "Standard", failResponse ? "Error" : "Success",
                terminalObserved ? "yes" : "no",
                harness.hipOnlineReply ? "yes" : "no", liveReplies);
    server.disconnect();
    return leaked;
}

int main(int argc, char **argv)
{
    QCoreApplication app(argc, argv);
    QTcpServer server;
    if (!server.listen(QHostAddress::LocalHost, 0))
        return 2;
    HipOnlineQuery query("");
    OnlineQueriesHarness harness;
    const bool standardSuccessLeaks = runCase(query, server, harness, false, false);
    const bool standardErrorLeaks = runCase(query, server, harness, true, false);
    const bool aavsoSuccessLeaks = runCase(query, server, harness, false, true);
    const bool aavsoErrorLeaks = runCase(query, server, harness, true, true);
    const bool leaked = standardSuccessLeaks || standardErrorLeaks || aavsoSuccessLeaks || aavsoErrorLeaks;
    std::printf("%s: terminal query replies are %s\n",
                leaked == ''' + ('true' if expect_leak else 'false') + r''' ? "PASS" : "FAIL",
                leaked ? "retained" : "released");
    return leaked == ''' + ('true' if expect_leak else 'false') + r''' ? 0 : 1;
}
'''
with tempfile.TemporaryDirectory(prefix="online-query-lifecycle-", dir=review) as build_dir:
    build = Path(build_dir)
    test_cpp = build / "test.cpp"
    moc_cpp = build / "moc_HipOnlineQuery.cpp"
    executable = build / "test"
    test_cpp.write_text(harness_cpp)
    subprocess.run(["/usr/lib/qt6/libexec/moc", str(source / "plugins/OnlineQueries/src/HipOnlineQuery.hpp"), "-o", str(moc_cpp)], check=True)
    flags = shlex.split(subprocess.check_output(["pkg-config", "--cflags", "--libs", "Qt6Core", "Qt6Network"], text=True))
    environment = os.environ.copy()
    environment["TMPDIR"] = str(build)
    subprocess.run([
        "g++", "-std=c++17", "-fPIC", "-I", str(source / "plugins/OnlineQueries/src"),
        "-I", str(source / "src/core"), str(test_cpp),
        str(source / "plugins/OnlineQueries/src/HipOnlineQuery.cpp"), str(moc_cpp),
        *flags, "-o", str(executable),
    ], check=True, env=environment)
    subprocess.run([str(executable)], check=True)
