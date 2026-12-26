import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.LocalDateTime;
import java.util.List;

/** Confere os Passos 4 e 5. Rode: bash rodar.sh ConfereRegistro */
public class ConfereRegistro {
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
        Path pasta = Files.createTempDirectory("confere");
        Path arquivo = pasta.resolve("teste.log");
        Registro registro = new Registro(arquivo);
        registro.info("programa aberto");
        List<String> linhas = Files.readAllLines(arquivo);
        conferir("uma linha", 1, linhas.size());
        conferir("termina com o nível e a mensagem", true, linhas.get(0).endsWith(" INFO programa aberto"));
        conferir("começa com a data", true, linhas.get(0).startsWith(LocalDateTime.now().getYear() + "-"));
        registro.erro("falha no menu", new IllegalStateException("sem técnico"));
        linhas = Files.readAllLines(arquivo);
        conferir("a segunda não apaga a primeira", 2, linhas.size());
        conferir("traz a mensagem da exceção", true, linhas.get(1).contains("sem técnico"));
        conferir("traz o tipo da exceção", true, linhas.get(1).contains("IllegalStateException"));
        conferir("traz o lugar", true, linhas.get(1).contains("ConfereRegistro.java"));
        try {
            List.of().get(0);
        } catch (RuntimeException erro) {
            registro.erro("lista vazia", erro);
        }
        conferir("pula as linhas da biblioteca", true, Files.readAllLines(arquivo).get(2).contains("ConfereRegistro.java"));
        new Registro(pasta.resolve("nao-existe").resolve("x.log")).info("sem pasta, sem escândalo");
        conferir("a falha do registro não derruba o programa", true, true);

        HelpDesk desk = new HelpDesk(new AvisoNoRegistro(registro));
        desk.abrir("Lab 2", "Mouse; teclado", "baixa", LocalDateTime.of(2027, 3, 8, 8, 0));
        linhas = Files.readAllLines(arquivo);
        conferir("o aviso foi para o registro", true, linhas.get(3).endsWith("INFO #1 (comum): recebido, prazo de 120 h"));
        Path copia = pasta.resolve("copia.csv");
        conferir("a cópia conta os chamados", 1, Copia.salvar(desk.getChamados(), copia));
        conferir("a linha do chamado", "1;Lab 2;comum;baixa;ABERTO;Mouse, teclado", Files.readAllLines(copia).get(1));
        System.out.println(certos + " de " + total + " certos");
    }
}
