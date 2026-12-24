#!/bin/sh
# 본 게임 데이터 전부 다시 만들기: sh tools/main/build.sh
cd "$(dirname "$0")" || exit 1
set -e
python3 characters.py
python3 personas.py
python3 news.py
python3 common.py
for f in c[0-9]*.py; do python3 "$f"; done
python3 campaign.py
python3 check.py
