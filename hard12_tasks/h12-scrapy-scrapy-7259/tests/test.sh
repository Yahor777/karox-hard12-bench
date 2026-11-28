#!/bin/bash
# HARD12 grader for scrapy/scrapy#7259: F2P (3) must pass (they failed at base),
# P2P (725) must still pass. Hidden test patch is applied only here.
set -u
cd /testbed
git config --global --add safe.directory /testbed
# Keep the agent's final change for analysis (grading does not read it).
mkdir -p /logs/verifier; (git add -A -N . && git diff HEAD) > /logs/verifier/agent.diff 2>/dev/null; git reset -q 2>/dev/null
TEST_FILES=$(grep -E '^diff --git a/' /tests/test_patch.diff | sed -E 's#^diff --git a/(.+) b/.*$#\1#')
for f in $TEST_FILES; do git checkout d42b23d78a4f14e53837b67cdec527c4c9c48dee -- "$f" >/dev/null 2>&1; done  # one by one: a new file must not abort the rest
for f in $TEST_FILES; do git cat-file -e d42b23d78a4f14e53837b67cdec527c4c9c48dee:"$f" 2>/dev/null || rm -f "$f"; done
git apply -v /tests/test_patch.diff >/tmp/test_patch.log 2>&1 || patch --batch -f -p1 -i /tests/test_patch.diff >>/tmp/test_patch.log 2>&1 || true
source /opt/conda/bin/activate testbed 2>/dev/null || true
timeout 900 python -m pytest --no-header -rA --tb=no --color=no -p no:cacheprovider tests/test_command_check.py tests/test_command_crawl.py tests/test_command_fetch.py tests/test_command_parse.py tests/test_command_runspider.py tests/test_command_shell.py tests/test_commands.py tests/test_core_downloader.py tests/test_crawler.py tests/test_downloader_handler_httpx.py tests/test_downloader_handler_twisted_ftp.py tests/test_downloader_handler_twisted_http10.py tests/test_downloader_handler_twisted_http11.py tests/test_downloader_handler_twisted_http2.py tests/test_downloaderslotssettings.py tests/test_engine.py tests/test_engine_loop.py tests/test_extension_periodic_log.py tests/test_extension_telnet.py tests/test_feedexport.py tests/test_feedexport_batch.py tests/test_feedexport_storages.py tests/test_http2_client_protocol.py tests/test_logstats.py tests/test_mail.py tests/test_pipeline_files.py tests/test_pipelines.py tests/test_pqueues.py tests/test_scheduler.py tests/test_spidermiddleware_process_start.py tests/test_utils_asyncio.py tests/test_utils_defer.py tests/test_utils_reactor.py tests/test_webclient.py tests/test_zz_resources.py tests/utils/__init__.py tests/utils/decorators.py > /tmp/eval_tests.log 2>&1 || true
FAIL=$(python3 - <<'PYEOF'
# Fixed-string match; pytest -rA truncates parametrised ids at the first space,
# so an id with "[" but no closing "]" is matched as a line prefix.
lines = open("/tmp/eval_tests.log", errors="replace").read().splitlines()
missing = []
for i in (x for x in open("/tests/expected_passed.txt").read().splitlines() if "::" in x):
    p = "PASSED " + i
    trunc = "[" in i and not i.endswith("]")
    if not any(l.startswith(p) and (trunc or l[len(p):] in ("",) or l[len(p):].startswith(" ")) for l in lines):
        missing.append(i)
open("/tmp/eval_missing.log", "w").write("".join("NOT PASSED: " + m + chr(10) for m in missing))
print(1 if missing else 0)
PYEOF
)
mkdir -p /logs/verifier
echo $([ "$FAIL" -eq 0 ] && echo 1 || echo 0) > /logs/verifier/reward.txt
cp -f /tmp/eval_tests.log /tmp/test_patch.log /tmp/eval_missing.log /logs/verifier/ 2>/dev/null || true
exit 0
