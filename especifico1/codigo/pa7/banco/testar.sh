#!/bin/bash
# Compila src/ e teste/ e roda os testes. Uso: bash testar.sh   ou   bash testar.sh RegrasTest
set -e
cd "$(dirname "$0")"
if [ ! -e lib/junit.jar ] || [ ! -e lib/postgresql.jar ]; then echo "falta um arquivo na lib: rode o baixar.sh"; exit 1; fi
QUAIS=(--scan-class-path=bin)
if [ -n "$1" ]; then QUAIS=(--select-class "$1"); fi
rm -rf bin
javac -Xlint:all,-serial -cp lib/junit.jar -d bin src/*.java teste/*.java
java -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8 -jar lib/junit.jar execute --class-path bin --class-path lib/postgresql.jar "${QUAIS[@]}" --include-engine junit-jupiter --fail-if-no-tests --disable-banner --details=tree
