#!/bin/bash
# Baixa o JUnit e o driver do PostgreSQL do repositório oficial e confere se chegaram inteiros.
# Uso: bash baixar.sh
set -e
cd "$(dirname "$0")"
SITE=https://repo1.maven.org/maven2/org
mkdir -p lib
pegar() { # nome, endereço, soma
  if [ ! -e "lib/$1" ]; then curl -fsSL -o "lib/$1" "$SITE/$2"; fi
  if echo "$3  lib/$1" | sha256sum -c --quiet; then
    echo "pronto: lib/$1"
  else
    rm -f "lib/$1"
    echo "o arquivo veio diferente do esperado e foi apagado: $1"
    exit 1
  fi
}
pegar junit.jar junit/platform/junit-platform-console-standalone/6.1.3/junit-platform-console-standalone-6.1.3.jar \
  e62b96ac475dbcde8599ea905d088f65d90778f86e259b856a49fa5c4ea256ec
pegar postgresql.jar postgresql/postgresql/42.7.15/postgresql-42.7.15.jar \
  9776fca62dfc84f312d5c1aff9791f6f3cf56d518a8eca4a3a8dca7a95ef8881
