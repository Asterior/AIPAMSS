#!/bin/bash
set -e

echo "[VM] Preparing sandbox"
cd ~/sandbox_run

rm -f strace.log files.log net.pcap

chmod +x sample.sh 2>/dev/null || true

echo "[VM] Executing sample under strace"
strace -f -o strace.log ./sample.sh &
PID=$!

sleep 5
kill $PID 2>/dev/null || true

echo "[VM] Capturing file activity"
ls -l /tmp > files.log

echo "[VM] Capturing network activity"
timeout 5 tcpdump -i any -w net.pcap >/dev/null 2>&1 || true

echo "MONITOR_DONE"


