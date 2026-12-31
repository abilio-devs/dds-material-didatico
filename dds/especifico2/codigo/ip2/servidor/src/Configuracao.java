import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Properties;

/** O que muda de um lugar para outro. O programa é o mesmo; quem muda é o ambiente. */
public class Configuracao {
    private static final String SO_AQUI = "127.0.0.1";
    private final Map<String, String> ambiente;

    /** @param ambiente as variáveis de ambiente: System.getenv() no programa, e um mapa nos testes */
    public Configuracao(Map<String, String> ambiente) {
        this.ambiente = ambiente;
    }

    /** O valor, sem espaços nas pontas. Variável que não existe ou está vazia vira o padrão. */
    private String ler(String nome, String padrao) {
        String valor = ambiente.getOrDefault(nome, "").trim();
        return valor.isEmpty() ? padrao : valor;
    }

    /** Quem escolhe a porta é a hospedagem. Em casa, 8080. */
    public int porta() {
        throw new UnsupportedOperationException("escreva no Passo 2");
    }

    /** De quem o programa aceita visita. Sem dizer nada, só deste computador. */
    public String endereco() {
        throw new UnsupportedOperationException("escreva no Passo 2");
    }

    public boolean abertoParaARede() {
        return !endereco().equals(SO_AQUI);
    }

    /** O usuário e a senha que o porteiro pede. Vazio quando não há porteiro. */
    public String acessoUsuario() {
        return ler("ACESSO_USUARIO", "");
    }

    public String acessoSenha() {
        return ler("ACESSO_SENHA", "");
    }

    /** Na hospedagem, o disco é apagado: o registro vai para a tela, que ela guarda. */
    public boolean registroNaTela() {
        return ler("REGISTRO", "arquivo").equals("tela");
    }

    public boolean temBanco() {
        return !ler("BANCO_URL", "").isEmpty();
    }

    /** Os dados do banco, com os nomes que o driver do PostgreSQL espera. */
    public Properties banco() {
        Properties dados = new Properties();
        dados.setProperty("url", ler("BANCO_URL", ""));
        dados.setProperty("user", ler("BANCO_USUARIO", ""));
        dados.setProperty("password", ler("BANCO_SENHA", ""));
        return dados;
    }

    /** O que falta para ligar. Diz o NOME da variável, e nunca o valor. */
    public List<String> problemas() {
        List<String> faltam = new ArrayList<>();
        // Passo 2: aberto para a rede, exija o banco e o porteiro.
        // Passo 2: com banco, exija o usuário e a senha dele.
        return faltam;
    }

    private void exigir(String nome, String motivo, List<String> faltam) {
        if (ler(nome, "").isEmpty()) {
            faltam.add("falta " + nome + ": " + motivo);
        }
    }
}
