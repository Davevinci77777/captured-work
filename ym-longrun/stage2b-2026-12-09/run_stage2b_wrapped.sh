#!/bin/bash
# Instrumented launcher for YM-LONGRUN-001 Stage 2b (execution only).
cd /home/hatch/workspace/ym-sim || exit 99
mkdir -p longrun_stage2b
EXITLOG=/home/hatch/workspace/ym-sim/longrun_stage2b_exit.log
RUNLOG=/home/hatch/workspace/ym-sim/longrun_stage2b.log
echo "$(date -u +%FT%TZ) WRAPPER START pid=$$" >> "$EXITLOG"
PYTHONPATH=/home/hatch/.local/lib/python3.12/site-packages python3 -u ym_longrun_stage2b.py >> "$RUNLOG" 2>&1 &
PYPID=$!
echo "$(date -u +%FT%TZ) PYTHON PID=$PYPID" >> "$EXITLOG"
( while kill -0 "$PYPID" 2>/dev/null; do
    RSS=$(ps -o rss= -p "$PYPID" 2>/dev/null | tr -d ' ')
    AVAIL=$(awk '/MemAvailable/{print $2}' /proc/meminfo)
    echo "$(date -u +%FT%TZ) RSS_KB=${RSS:-gone} MEMAVAIL_KB=$AVAIL" >> "$EXITLOG"
    sleep 60
  done ) &
wait "$PYPID"
CODE=$?
if [ "$CODE" -gt 128 ]; then SIG=$((CODE-128)); else SIG=0; fi
echo "$(date -u +%FT%TZ) PYTHON EXIT code=$CODE signal=$SIG" >> "$EXITLOG"
echo "WRAPPER: python exited code=$CODE signal=$SIG at $(date -u +%FT%TZ)" >> "$RUNLOG"
exit "$CODE"
