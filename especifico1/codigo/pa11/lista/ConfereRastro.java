import java.util.List;

/** Confere o Rastro.java. */
public class ConfereRastro {
    private static int certos;
    private static int total;

    static void ver(String nome, Object esperado, Object veio) {
        total++;
        if (esperado.equals(veio)) {
            certos++;
            System.out.println("ok: " + nome);
        } else {
            System.out.println("FALTA: " + nome + ": esperava " + esperado + " e veio " + veio);
        }
    }

    public static void main(String[] args) {
        List<String> pedidos = List.of("P1", "P2", "P3", "P4");
        ver("quem não tem prova", List.of("P2", "P4"), Rastro.semProva(pedidos, List.of("P1:t1", "P3:t2", "P3:t3")));
        ver("todos com prova", List.of(), Rastro.semProva(List.of("P1"), List.of("P1:t1")));
        ver("P1 não é P12", List.of("P1"), Rastro.semProva(List.of("P1"), List.of("P12:t1")));
        ver("prova de um pedido que não existe", List.of("P9:t4"), Rastro.sobrando(pedidos, List.of("P1:t1", "P9:t4")));
        ver("porcentagem com prova", 50, Rastro.porcentagem(pedidos, List.of("P1:t1", "P3:t2")));
        ver("sem pedidos, zero", 0, Rastro.porcentagem(List.of(), List.of()));
        System.out.println(certos + " de " + total);
    }
}
