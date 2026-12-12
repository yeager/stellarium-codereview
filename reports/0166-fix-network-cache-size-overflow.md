# Fix network cache size overflow

## Finding

main/network_cache_size stores the network disk cache limit in megabytes. StelApp multiplied this int setting by 1,024 twice before passing it to Qt's qint64 cache-size API. Large valid int values therefore triggered signed overflow and could set an unintended cache limit.

## Change

Convert the configured megabyte count to qint64 before multiplying. Add a regression test for the default and maximum int values.

## Verification

- Reproduced the previous multiplication under UndefinedBehaviorSanitizer: INT_MAX * 1048576 reports signed integer overflow.
- Built stelMain and testNetworkCacheSize with Qt 6.11.2 and GCC 15.3.0.
- testNetworkCacheSize: 3 QtTest cases passed (including setup and cleanup).
- git diff --check passed.
