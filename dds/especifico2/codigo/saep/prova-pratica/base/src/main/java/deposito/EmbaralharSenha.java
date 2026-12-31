package deposito;

/** Recebe uma senha e mostra o que vai para a coluna senha da tabela conta. */
public class EmbaralharSenha {
    public static void main(String[] args) {
        String senha = IO.readln("Senha inventada, sem acento, com 12 letras ou mais: ");
        if (senha == null || senha.length() < 12) {
            IO.println("Curta demais. Tente uma frase.");
            return;
        }
        if (senha.chars().anyMatch(letra -> letra > 126)) {
            IO.println("Sem acento, por favor: cada terminal manda acento de um jeito.");
            return;
        }
        IO.println(new Seguranca().embaralhador().encode(senha));
    }
}
