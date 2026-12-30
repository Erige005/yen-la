#!/bin/zsh
# thu.sh <ten> <lenh console>: chay an, chup 6 diem, do fps
cd ~/Projects/yen-la; mkdir -p build; UE="/Users/Shared/Epic Games/UE_5.9"; rm -rf unreal/YenLa/Saved/Screenshots/MacEditor
"$UE/Engine/Binaries/Mac/UnrealEditor.app/Contents/MacOS/UnrealEditor" "$PWD/unreal/YenLa/YenLa.uproject" /Game/YenLa/BanDo/YenLa -game -RenderOffscreen -ThuNghiem ${DIEM:+-DiemThu=$DIEM} -Gio=${GIO:-0} ${DUONG:+-DuongThu=$DUONG} -ResX=1600 -ResY=1000 -ForceRes -nosplash -unattended -nosound -stdout -ExecCmds="t.MaxFPS 0,r.VSync 0,$2" > build/game_$1.log 2>&1
grep -E "THU |Fatal|Assertion" build/game_$1.log | cut -c38-200 | sort -u; [ -n "$DUONG" ] && exit 0; mkdir -p build/thu_$1; cp unreal/YenLa/Saved/Screenshots/MacEditor/*.png build/thu_$1/
