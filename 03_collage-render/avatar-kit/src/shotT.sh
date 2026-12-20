#!/bin/bash
# usage: shotT.sh hash W H out.png  (透明底)
google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars --default-background-color=00000000 --window-size=$2,$3 --virtual-time-budget=3000 --screenshot="$4" "file:///tmp/kit/kit.html#$1" 2>&1 | tail -1
