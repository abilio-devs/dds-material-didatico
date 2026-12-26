import java.util.List;
import java.util.Map;

/** Confere o exercício 17. Crie a classe Diario. */
public class ConfereDiario {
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

    public static void main(String[] args) {
        List<String> linhas = List.of(
                "2027-06-07T08:00:00 INFO programa aberto",
                "2027-06-07T08:01:10 INFO #1 (conta): recebido, prazo de 4 h",
                "2027-06-07T08:03:42 ERRO falha no menu | java.lang.NullPointerException | Principal.java:40",
                "linha estragada",
                "2027-06-07T09:15:00 ERRO falha ao guardar a cópia | java.io.IOException | Copia.java:22",
                "2027-06-07T09:20:00 INFO o usuário disse ERRO na conversa");
        conferir("conta por nível", Map.of("INFO", 3, "ERRO", 2), Diario.contar(linhas));
        conferir("primeira falha", "2027-06-07T08:03:42", Diario.primeiraFalha(linhas));
        conferir("sem falhas", "nenhuma", Diario.primeiraFalha(linhas.subList(0, 2)));
        conferir("registro vazio", Map.of(), Diario.contar(List.of()));
        System.out.println(certos + " de " + total + " certos");
    }
}
