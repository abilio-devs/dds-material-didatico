#!/bin/bash
# Compila src/ em bin/ e roda. Uso: bash rodar.sh   ou   bash rodar.sh Conectar
set -e
cd "$(dirname "$0")"
if [ ! -e lib/postgresql.jar ]; then echo "falta o lib/postgresql.jar: rode o baixar.sh"; exit 1; fi
case "$(uname -s)" in MINGW* | MSYS* | CYGWIN*) SEP=";" ;; *) SEP=":" ;; esac
rm -rf bin
javac -Xlint:all,-serial -d bin src/*.java
java -Dstdin.encoding=UTF-8 -Dstdout.encoding=UTF-8 -cp "bin${SEP}lib/postgresql.jar" "${1:-Principal}"
