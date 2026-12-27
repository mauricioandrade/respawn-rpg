#!/bin/bash
# Gera os pacotes de Windows e Linux em build/. Precisa do Godot e dos modelos de exportação da mesma versão.
set -euo pipefail
cd "$(dirname "$0")/.."
version=$(sed -n 's/^config\/version="\(.*\)"/\1/p' project.godot)
extras=tools/distribuicao
mkdir -p build/windows build/linux
godot --headless --import > build/import.log 2>&1
godot --headless --export-release Windows > build/windows.log 2>&1
godot --headless --export-release Linux > build/linux.log 2>&1
for target in windows linux; do
	if grep -E "SCRIPT ERROR|Parse Error|Export failed|Cannot export" "build/$target.log"; then exit 1; fi
	cp "$extras/LEIA-ME.txt" "build/$target/"
	cp assets/fonts/OFL.txt "build/$target/LICENCA-FONTE.txt"
	godot --headless -s "res://$extras/licencas.gd" -- "$PWD/build/$target/LICENCAS-GODOT.txt" > /dev/null 2>&1
	test -s "build/$target/LICENCAS-GODOT.txt"
done
# O Bloco de Notas antigo não quebra linha só com LF.
sed -i 's/\r*$/\r/' build/windows/*.txt
rm -f "build/Respawn-$version-windows.zip" "build/Respawn-$version-linux.tar.gz"
(cd build/windows && zip -qr "../Respawn-$version-windows.zip" .)
tar -czf "build/Respawn-$version-linux.tar.gz" -C build/linux .
ls -lh build/Respawn-"$version"-*
