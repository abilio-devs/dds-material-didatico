# Acha as linguagens da pasta ferramentas e põe no PATH deste terminal.
# Use no Git Bash: source ~/ferramentas/ambiente.sh
FERRAMENTAS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
for pasta in "$FERRAMENTAS"/jdk*/bin "$FERRAMENTAS"/node* "$FERRAMENTAS"/php* "$FERRAMENTAS"/go/bin; do
  if [ -d "$pasta" ]; then
    PATH="$pasta:$PATH"
    echo "pronto: ${pasta#"$FERRAMENTAS"/}"
  fi
done
export PATH
