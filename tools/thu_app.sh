#!/bin/zsh
# thu trong app da dong goi: thu_app.sh <ten> <co...>. Tep phai nam trong hop cat cua app.
cd ~/Projects/yen-la; A="$PWD/build/ban_choi/Mac/YenLa.app"; X="$A/Contents/MacOS/$(ls "$A/Contents/MacOS" | head -1)"; N=$1; shift
"$X" -RenderOffscreen -ResX=1600 -ResY=1000 -ForceRes -unattended -nosound -stdout $@ -ExecCmds="t.MaxFPS 0,r.VSync 0" > build/app_$N.log 2>&1 & P=$!; for i in {1..220}; do kill -0 $P 2>/dev/null || break; sleep 1; done; kill $P 2>/dev/null; grep -E "TRON|KET|fps|Fatal" build/app_$N.log | cut -c45-120 | sort -u
