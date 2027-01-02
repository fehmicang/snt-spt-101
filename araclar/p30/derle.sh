#!/bin/sh
# v42 tam derleme: v40 temelinden Parti 28, 29 ve 30
set -e; cd "$(dirname "$0")/../.."; rm -f data/sorular-tv.js data/sorular-oyun.js
python3 araclar/p28/build28.py >/tmp/b28; python3 araclar/p29/build29.py >/tmp/b29; python3 araclar/p30/build30.py | tail -3
python3 araclar/p28/apply28.py; python3 araclar/p30/apply30.py
