#!/bin/bash
echo "MALWARE SANDBOX TEST $(date)" >> /home/asterior/sandbox_log.txt
curl -s https://example.com >/dev/null 2>&1 || true
