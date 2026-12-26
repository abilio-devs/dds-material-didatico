#!/bin/bash
# Roda os seus testes contra versões estragadas da classe. Teste bom acusa todas.
# Uso: bash cacar.sh PASTA   (a PASTA tem a classe certa, os seus testes e a pasta mutantes)
P="${1:?diga a pasta}"; AQUI="$(cd "$(dirname "$0")" && pwd)"; J="$AQUI/testes/lib/junit.jar"
if [ ! -e "$J" ]; then echo "falta o junit.jar: rode bash baixar.sh testes"; exit 1; fi
cd "$P" || exit 1
if ! ls ./*Test.java > /dev/null 2>&1; then echo "falta o seu arquivo de testes, com nome terminado em Test.java"; exit 1; fi
rodar() { # arquivos da classe
  rm -rf bin
  javac -encoding UTF-8 -cp "$J" -d bin "$@" ./*Test.java || return 9
  java -jar "$J" execute --class-path bin --scan-class-path --disable-banner --details=none --fail-if-no-tests > /dev/null 2>&1
}
CLASSES=(); for f in ./*.java; do case "$f" in *Test.java) ;; *) CLASSES+=("$f") ;; esac; done
rodar "${CLASSES[@]}"; r=$?
if [ $r = 9 ]; then echo "os testes não compilam"; exit 1; fi
if [ $r != 0 ]; then echo "os testes não passam com a classe certa: conserte antes de caçar"; exit 1; fi
total=0; pegos=0
for m in mutantes/*/; do
  total=$((total + 1))
  if rodar "$m"*.java; then echo "ESCAPOU  $m"; else pegos=$((pegos + 1)); echo "pego     $m"; fi
done
rm -rf bin
echo "$pegos de $total pegos"
