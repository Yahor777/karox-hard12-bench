#!/usr/bin/env bash
# junit1 ($0, no model): did KaroX's injected --junitxml make pytest hang in bc73h (two iceberg trials)?
# Same image, the feature arm's final diff, no network (as Harbor's egress allowlist), the command that
# hung, run with and without PYTEST_ADDOPTS=--junitxml...; duration and tail for each.
set -uo pipefail
mkdir -p out
T=hard12_tasks
declare -A CMD=(
  [3287]="python -m pytest tests/table tests/io/test_pyarrow.py -q -p no:cacheprovider"
  [3501]="python -m pytest tests/expressions tests/table tests/io tests/test_schema.py tests/catalog -q -p no:cacheprovider"
)
for t in 3287 3501; do
  img=junit1-$t
  docker build -q -t $img $T/h12-apache-iceberg-python-$t/environment >/dev/null || { echo "build $t failed" | tee -a out/summary.txt; continue; }
  for mode in plain junit; do
    env=(); [ $mode = junit ] && env=(-e "PYTEST_ADDOPTS=--junitxml=/tmp/j.xml -o junit_family=xunit1")
    start=$(date +%s)
    docker run --rm --network none --entrypoint bash "${env[@]}" -v "$PWD/probes/junit1/$t.diff:/d.diff:ro" $img \
      -c "cd /testbed && git apply /d.diff && timeout 900 ${CMD[$t]} 2>&1 | tail -15; echo rc=\${PIPESTATUS[0]}" \
      >out/$t-$mode.log 2>&1
    echo "$t $mode $(( $(date +%s) - start ))s $(tail -2 out/$t-$mode.log | tr '\n' ' ')" | tee -a out/summary.txt
  done
done
