#!/bin/bash
# Compila src/ em bin/ e roda. Uso: bash rodar.sh   ou   bash rodar.sh ConfereQuadro
set -e
cd "$(dirname "$0")"
CLASSE="${1:-Principal}"
ARQUIVOS=(src/*.java)
if [ -e "confere/$CLASSE.java" ]; then ARQUIVOS+=("confere/$CLASSE.java"); fi
rm -rf bin
javac -Xlint:all,-serial -d bin "${ARQUIVOS[@]}"
java -Dstdin.encoding=UTF-8 -Dstdout.encoding=UTF-8 -cp bin "$CLASSE"
