#!/bin/zsh
cd ~/Projects/yen-la; mkdir -p build; UE="/Users/Shared/Epic Games/UE_5.9"; C="$UE/Engine/Binaries/Mac/UnrealEditor-Cmd"; U="$PWD/unreal/YenLa/YenLa.uproject"
/Applications/Blender.app/Contents/MacOS/Blender -b --python-exit-code 1 --python blender/xuat.py 2>&1 | grep -E "KHOI|Error|line [0-9]+"
"$UE/Engine/Build/BatchFiles/Mac/Build.sh" YenLaEditor Mac Development -project="$U" -waitmutex > build/bien_dich.log 2>&1; grep -E "error:|Result" build/bien_dich.log | head -5
"$C" "$U" -run=pythonscript -script="$PWD/unreal/YenLa/Script/nhap.py" -AllowCommandletRendering -unattended -nosplash -stdout > build/nhap.log 2>&1; grep -E "YENLA|LogPython: Error" build/nhap.log | grep -v LogInit | cut -c50-220 | tail -8
rm -f unreal/YenLa/Content/YenLa/BanDo/YenLa.umap
"$C" "$U" -run=pythonscript -script="$PWD/unreal/YenLa/Script/man_choi.py" -AllowCommandletRendering -unattended -nosplash -stdout > build/man.log 2>&1; grep -E "YENLA|LogPython: Error" build/man.log | grep -v LogInit | cut -c50-200 | tail -4
./tools/thu.sh v2 "r.VSync 0"
