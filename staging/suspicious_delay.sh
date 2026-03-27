#!/bin/bash
echo "[suspicious] initial sleep (evasion)"
sleep 20

echo "[suspicious] creating temp files"
for i in {1..5}; do
  echo "data_$i" >> /tmp/suspicious_$i.log
  sleep 3
done

echo "[suspicious] done"
