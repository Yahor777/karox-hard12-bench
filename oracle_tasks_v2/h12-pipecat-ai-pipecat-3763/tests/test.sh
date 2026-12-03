#!/bin/bash
# Acceptance-oracle audit: keep the suite the agent wrote; nothing is graded here.
cd /testbed
git config --global --add safe.directory /testbed
mkdir -p /logs/verifier
(git add -A -N . && git diff HEAD) > /logs/verifier/agent.diff 2>/dev/null; git reset -q 2>/dev/null
echo 0 > /logs/verifier/reward.txt
exit 0
