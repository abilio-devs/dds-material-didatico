#!/bin/bash
# Compila uma pasta de exercício junto com a sua classe Banco e roda.
# Uso, na pasta pa7: bash com_banco.sh PASTA CLASSE      Exemplo: bash com_banco.sh correio Correio
set -e
AQUI="$(cd "$(dirname "$0")" && pwd)"; P="$(cd "${1:?diga a pasta}" && pwd)"
cd "$AQUI/banco"
if [ ! -e lib/postgresql.jar ]; then echo "falta o lib/postgresql.jar: rode bash banco/baixar.sh"; exit 1; fi
if [ ! -e src/Banco.java ]; then echo "falta a sua classe Banco, em banco/src"; exit 1; fi
if [ ! -e banco.properties ]; then echo "falta o banco/banco.properties"; exit 1; fi
case "$(uname -s)" in MINGW* | MSYS* | CYGWIN*) SEP=";" ;; *) SEP=":" ;; esac
rm -rf bin
javac -Xlint:all,-serial -d bin src/Banco.java "$P"/*.java
java -Dstdin.encoding=UTF-8 -Dstdout.encoding=UTF-8 -cp "bin${SEP}lib/postgresql.jar" "${2:?diga a classe}"
rm -rf bin
