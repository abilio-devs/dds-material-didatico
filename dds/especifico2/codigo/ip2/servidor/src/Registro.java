import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.time.LocalDateTime;
import java.time.temporal.ChronoUnit;

/** O diário do programa: uma linha por acontecimento, num arquivo que só cresce. */
public class Registro {
    private final Path arquivo;

    /** Escreve na tela, para quem guarda a saída do programa, como uma hospedagem. */
    public Registro() {
        this(null);
    }

    public Registro(Path arquivo) {
        this.arquivo = arquivo;
    }

    /** Anota algo esperado, como a abertura de um chamado. */
    public void info(String mensagem) {
        escrever("INFO", mensagem);
    }

    /**
     * Anota uma falha, com o tipo da exceção e a linha do programa em que ela nasceu.
     *
     * @param mensagem o que o programa tentava fazer
     * @param erro a exceção que interrompeu a tentativa
     */
    public void erro(String mensagem, Exception erro) {
        escrever("ERRO", mensagem + " | " + erro + " | " + ondeNasceu(erro));
    }

    /** A primeira linha da pilha que não é da biblioteca do Java. */
    private static String ondeNasceu(Exception erro) {
        for (StackTraceElement passo : erro.getStackTrace()) {
            if (passo.getModuleName() == null) {
                return passo.toString();
            }
        }
        return "lugar desconhecido";
    }

    private void escrever(String nivel, String mensagem) {
        String linha = LocalDateTime.now().truncatedTo(ChronoUnit.SECONDS) + " " + nivel + " " + mensagem + "\n";
        if (arquivo == null) {
            System.out.print(linha);
            return;
        }
        try {
            Files.writeString(arquivo, linha, StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException falha) {
            System.err.println("Não consegui escrever no registro: " + falha);
        }
    }
}
