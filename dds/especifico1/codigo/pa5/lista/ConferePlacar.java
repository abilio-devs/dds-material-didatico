import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.NoSuchFileException;
import java.nio.file.Path;

/** Confere o exercício 7. Crie a classe Placar. */
public class ConferePlacar {
    static int certos = 0;
    static int total = 0;

    static void conferir(String caso, Object esperado, Object veio) {
        total++;
        if (esperado.equals(veio)) {
            certos++;
            System.out.println("certo   " + caso);
        } else {
            System.out.println("ERRADO  " + caso + ": esperava <" + esperado + ">, veio <" + veio + ">");
        }
    }

    /** Certo se a ação for recusada com uma exceção. */
    static void recusa(String caso, Runnable acao) {
        total++;
        try {
            acao.run();
            System.out.println("ERRADO  " + caso + ": devia ser recusado");
        } catch (IllegalArgumentException | IllegalStateException erro) {
            certos++;
            System.out.println("certo   " + caso);
        }
    }

    public static void main(String[] args) throws IOException {
        Path arquivo = Files.createTempFile("placar", ".txt");
        Files.writeString(arquivo, "Azul;30\nVerde;doze\n\nVermelho;25\nAzul;5\nsem ponto e virgula\n");
        Placar placar = new Placar();
        conferir("três linhas boas", 3, placar.ler(arquivo));
        conferir("duas ruins", 2, placar.getRuins());
        conferir("soma a mesma equipe", 35, placar.pontos("Azul"));
        conferir("equipe que não existe", 0, placar.pontos("Roxo"));
        try {
            placar.ler(Path.of("nao-existe.txt"));
            conferir("arquivo que falta", "exceção", "nada");
        } catch (NoSuchFileException erro) {
            conferir("arquivo que falta sobe para quem chamou", true, true);
        }
        System.out.println(certos + " de " + total + " certos");
    }
}
