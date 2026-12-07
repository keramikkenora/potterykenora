#!/bin/bash
set -e
rm -rf /home/claude/dist && cp -r /home/claude/src /home/claude/dist
cd /home/claude/dist
python3 /home/claude/build/pages.py .
python3 /home/claude/build/icons.py .
python3 /home/claude/build/finalize.py .
rm -f styles.css site.js
