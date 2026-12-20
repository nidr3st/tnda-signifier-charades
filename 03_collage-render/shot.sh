#!/bin/bash
# usage: shot.sh A out.png
google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --window-size=1600,900 --virtual-time-budget=3000 --screenshot="$2" "file:///tmp/work/index.html#$1" 2>&1 | tail -1
