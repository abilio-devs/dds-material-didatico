#!/bin/bash
# Monta o pacote que a outra pessoa recebe. Rode na raiz do projeto. Uso: bash empacotar.sh 1.0.0
set -e
cd "$(dirname "$0")"
if [ -z "$1" ]; then echo "diga a versão, como em: bash empacotar.sh 1.0.0"; exit 1; fi
NOME="helpdesk-$1"
PASTA="dist/$NOME"
rm -rf bin dist
mkdir -p "$PASTA/lib"
javac -Xlint:all,-serial -d bin src/*.java
printf 'Main-Class: Ligar\nClass-Path: lib/postgresql.jar\n' > bin/manifesto.txt
jar --create --file "$PASTA/helpdesk.jar" --manifest bin/manifesto.txt -C bin .
cp lib/postgresql.jar "$PASTA/lib/"
cp -r web sql "$PASTA/"
cp banco.exemplo.properties README.md MANUAL.md LICENSE "$PASTA/"
printf '#!/bin/bash\ncd "$(dirname "$0")"\njava -Dstdout.encoding=UTF-8 -jar helpdesk.jar\n' > "$PASTA/ligar.sh"
printf '@echo off\r\nchcp 65001 > nul\r\ncd /d "%%~dp0"\r\njava -Dstdout.encoding=UTF-8 -jar helpdesk.jar\r\npause\r\n' > "$PASTA/ligar.bat"
if [ -e "$PASTA/banco.properties" ]; then echo "a senha entrou no pacote: pare"; exit 1; fi
jar --create --no-manifest --file "dist/$NOME.zip" -C dist "$NOME"
echo "pronto: dist/$NOME.zip"
