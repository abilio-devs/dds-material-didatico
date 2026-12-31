#!/usr/bin/env bash
# Liga a imagem como na nuvem, com pouca memória e um banco vazio, e confere o que o público veria.
# Uso: bash esteira/provar_imagem.sh NOME_DA_IMAGEM
set -euo pipefail

imagem="$1"
rede="prova-$$"

limpar() {
  docker rm -f "app-$$" "banco-$$" > /dev/null 2>&1 || true
  docker network rm "$rede" > /dev/null 2>&1 || true
}
trap limpar EXIT

docker network create "$rede" > /dev/null
docker run -d --name "banco-$$" --network "$rede" -e POSTGRES_USER=teste -e POSTGRES_PASSWORD=teste \
  postgres:16-alpine > /dev/null
until docker exec "banco-$$" pg_isready -q -h 127.0.0.1 -U teste; do sleep 1; done

docker run -d --name "app-$$" --network "$rede" --memory 512m -p 127.0.0.1:8088:8080 \
  -e BANCO_URL="jdbc:postgresql://banco-$$:5432/teste" -e BANCO_USUARIO=teste -e BANCO_SENHA=teste \
  "$imagem" > /dev/null

for tentativa in $(seq 60); do
  if curl -sf http://127.0.0.1:8088/api/saude; then
    echo
    break
  fi
  if [ "$tentativa" = 60 ]; then
    docker logs "app-$$" | tail -30
    echo "não ligou em 60 tentativas"
    exit 1
  fi
  sleep 1
done

# conferir ENDEREÇO CÓDIGO
conferir() {
  codigo=$(curl -s -o /dev/null -w '%{http_code}' "http://127.0.0.1:8088$1")
  echo "$1: $codigo"
  [ "$codigo" = "$2" ]
}
conferir / 200
conferir /chamados/41 200
conferir /api/chamados 401
conferir /v3/api-docs 404
echo "a imagem está pronta para ir ao ar"
