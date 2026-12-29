#!/bin/zsh
cd ~/Projects/yen-la; mkdir -p build; UE="/Users/Shared/Epic Games/UE_5.9"; C="$UE/Engine/Binaries/Mac/UnrealEditor-Cmd"; U="$PWD/unreal/YenLa/YenLa.uproject"
"$C" "$U" -run=pythonscript -script="$PWD/unreal/YenLa/Script/nhap.py" -AllowCommandletRendering -unattended -nosplash -stdout > build/nhap.log 2>&1; grep -E "YENLA|LogPython: Error" build/nhap.log | grep -v LogInit | cut -c50-240 | tail -9
grep -q "XONG NHAP" build/nhap.log || { echo "NHAP HONG"; exit 1; }
rm -f unreal/YenLa/Content/YenLa/BanDo/YenLa.umap
"$C" "$U" -run=pythonscript -script="$PWD/unreal/YenLa/Script/man_choi.py" -AllowCommandletRendering -unattended -nosplash -stdout > build/man.log 2>&1; grep -E "luu|LogPython: Error" build/man.log | grep -v LogInit | cut -c50-200
./tools/thu.sh v3 "r.VSync 0"
