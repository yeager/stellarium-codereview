"""Exercise overlapping AAVSO query ownership using production query code."""
from pathlib import Path
import os
import shlex
import subprocess
import tempfile

patch_repo = Path(__file__).resolve().parents[2]
source = patch_repo.parent / "stellarium-bugfix"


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
                return (text[start:end + 1]
                        .replace(f"OnlineQueries::{name}", f"OnlineQueriesHarness::{name}")
                        .replace("&OnlineQueries::", "&OnlineQueriesHarness::"))
    raise RuntimeError(f"unterminated function: {name}")


query_text = (source / "plugins/OnlineQueries/src/OnlineQueries.cpp").read_text()
query_function = extract_function(query_text, "queryAAVSO")
harness = r'''#include "HipOnlineQuery.hpp"
#include "StelTranslator.hpp"
#include <QCoreApplication>
#include <QPointer>
#include <QTcpServer>
#include <QTcpSocket>
#include <QEventLoop>
#include <QTimer>
#include <cstdio>

StelTranslator* StelTranslator::globalTranslator = nullptr;
QString StelTranslator::qtranslate(const QString& text, const QString&) const { return text; }

class FakeObject
{
public:
    QString getType() const { return QStringLiteral("Star"); }
    QString getID() const { return QStringLiteral("HIP 42"); }
};
using StelObjectP = FakeObject*;
#define STAR_TYPE QStringLiteral("Star")
class FakeManager
{
public:
    static FakeManager* instance() { static FakeManager manager; return &manager; }
    const QList<StelObjectP>& getSelectedObject() const { return selected; }
    QList<StelObjectP> selected;
};
#define GETSTELMODULE(type) FakeManager::instance()

class OnlineQueriesHarness : public QObject
{
public:
    HipOnlineQuery* hipQuery = nullptr;
    HipOnlineReply* hipOnlineReply = nullptr;
    QString aavsoHipUrl;
    int callbackCount = 0;
    void setOutputHtml(const QString&) {}
    void setEnabled(bool) {}
    void onAavsoHipQueryStatusChanged() { ++callbackCount; }
    void queryAAVSO();
};
''' + query_function + r'''

int main(int argc, char** argv)
{
    QCoreApplication app(argc, argv);
    QTcpServer server;
    if (!server.listen(QHostAddress::LocalHost, 0)) return 2;
    QObject::connect(&server, &QTcpServer::newConnection, &server, [&server]() {
        while (server.hasPendingConnections()) {
            QTcpSocket* socket = server.nextPendingConnection();
            QObject::connect(socket, &QTcpSocket::readyRead, socket, [socket]() { socket->readAll(); });
        }
    });

    FakeObject star;
    FakeManager::instance()->selected = {&star};
    HipOnlineQuery query{QString()};
    OnlineQueriesHarness online;
    online.hipQuery = &query;
    online.aavsoHipUrl = QString("http://127.0.0.1:%1/?hip=%2").arg(server.serverPort());

    online.queryAAVSO();
    QPointer<HipOnlineReply> first = online.hipOnlineReply;
    online.queryAAVSO();
    QPointer<HipOnlineReply> second = online.hipOnlineReply;
    QCoreApplication::sendPostedEvents(nullptr, QEvent::DeferredDelete);
    QCoreApplication::processEvents();

    const bool oldReplyReleased = first.isNull();
    const bool currentReplyKept = second && online.hipOnlineReply == second;
    std::printf("overlap cleanup: previous reply released=%s, current reply retained=%s\n",
                oldReplyReleased ? "yes" : "no", currentReplyKept ? "yes" : "no");
    if (online.hipOnlineReply) {
        QObject::disconnect(online.hipOnlineReply, nullptr, &online, nullptr);
        online.hipOnlineReply->deleteLater();
        online.hipOnlineReply = nullptr;
    }
    QCoreApplication::sendPostedEvents(nullptr, QEvent::DeferredDelete);
    return oldReplyReleased && currentReplyKept ? 0 : 1;
}
'''

with tempfile.TemporaryDirectory(prefix="online-query-overlap-", dir=source / ".build-tmp") as build_dir:
    build = Path(build_dir)
    cpp = build / "test.cpp"
    moc = build / "moc_HipOnlineQuery.cpp"
    binary = build / "test"
    cpp.write_text(harness)
    subprocess.run(["/usr/lib/qt6/libexec/moc", str(source / "plugins/OnlineQueries/src/HipOnlineQuery.hpp"), "-o", str(moc)], check=True)
    flags = shlex.split(subprocess.check_output(["pkg-config", "--cflags", "--libs", "Qt6Core", "Qt6Network"], text=True))
    env = os.environ.copy()
    env["TMPDIR"] = str(build)
    subprocess.run([
        "g++", "-std=c++17", "-fPIC", "-I", str(source / "plugins/OnlineQueries/src"),
        "-I", str(source / "src/core"), str(cpp),
        str(source / "plugins/OnlineQueries/src/HipOnlineQuery.cpp"), str(moc),
        *flags, "-o", str(binary)
    ], check=True, env=env)
    subprocess.run([str(binary)], check=True, env=env)
