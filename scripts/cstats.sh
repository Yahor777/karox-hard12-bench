#!/usr/bin/env bash
# Per-container resource use, every 5 s, from cgroup v2 (one line per running container):
#   <unix ts> <name> <cpu usage usec, cumulative> <memory.current> <memory.peak> <pids.current>
# The trial container holds the CLI, its tests and anything it spawns, so the last line per
# container gives that trial's CPU-seconds and peak memory, the same way for every CLI.
OUT=$1
while true; do
  ts=$(date +%s)
  for id in $(docker ps -q --no-trunc 2>/dev/null); do
    d=/sys/fs/cgroup/system.slice/docker-$id.scope
    [ -d "$d" ] || continue
    name=$(docker inspect -f '{{.Name}}' "$id" 2>/dev/null | tr -d /)
    cpu=$(awk '$1=="usage_usec"{print $2}' "$d/cpu.stat" 2>/dev/null)
    echo "$ts $name ${cpu:-?} $(cat "$d/memory.current" 2>/dev/null || echo ?) $(cat "$d/memory.peak" 2>/dev/null || echo ?) $(cat "$d/pids.current" 2>/dev/null || echo ?)"
  done >>"$OUT"
  sleep 5
done
