#!/bin/bash
# Baixa o JUnit do repositório oficial e confere se o arquivo chegou inteiro.
# Uso: bash baixar.sh PASTA_DO_PROJETO
set -e
VERSAO=6.1.3
SOMA=e62b96ac475dbcde8599ea905d088f65d90778f86e259b856a49fa5c4ea256ec
SITE=https://repo1.maven.org/maven2/org/junit/platform/junit-platform-console-standalone
LIB="${1:?diga a pasta do projeto}/lib"
mkdir -p "$LIB"
if [ ! -e "$LIB/junit.jar" ]; then
  curl -fsSL -o "$LIB/junit.jar" "$SITE/$VERSAO/junit-platform-console-standalone-$VERSAO.jar"
fi
if echo "$SOMA  $LIB/junit.jar" | sha256sum -c --quiet; then
  echo "pronto: $LIB/junit.jar"
else
  rm -f "$LIB/junit.jar"
  echo "o arquivo veio diferente do esperado e foi apagado"
  exit 1
fi
