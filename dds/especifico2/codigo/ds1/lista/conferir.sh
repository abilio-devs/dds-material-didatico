#!/bin/bash
# Roda um conferidor da lista. Uso: bash conferir.sh Versao
cd "$(dirname "$0")"
java -Dstdout.encoding=UTF-8 "Confere$1.java"
