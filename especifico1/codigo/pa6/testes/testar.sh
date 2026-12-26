#!/bin/bash
# Compila src/ e teste/ e roda os testes. Uso: bash testar.sh   ou   bash testar.sh RegrasTest
set -e
cd "$(dirname "$0")"
if [ ! -e lib/junit.jar ]; then echo "falta o lib/junit.jar: rode o baixar.sh"; exit 1; fi
QUAIS=(--scan-class-path)
if [ -n "$1" ]; then QUAIS=(--select-class "$1"); fi
rm -rf bin
javac -Xlint:all,-serial -cp lib/junit.jar -d bin src/*.java teste/*.java
java -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8 -jar lib/junit.jar execute --class-path bin "${QUAIS[@]}" --include-engine junit-jupiter --fail-if-no-tests --disable-banner --details=tree
