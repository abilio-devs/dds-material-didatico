import java.time.LocalDate;
import java.util.List;

/** Confere o Fluxo.java. */
public class ConfereFluxo {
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

    static LocalDate dia(int dia) {
        return LocalDate.of(2027, 8, dia);
    }

    public static void main(String[] args) {
        Cartao rapido = new Cartao("A", dia(9), dia(10));
        Cartao lento = new Cartao("B", dia(9), dia(13));
        Cartao andando = new Cartao("C", dia(10), null);
        Cartao novo = new Cartao("D", dia(12), null);
        Cartao naFila = new Cartao("E", null, null);
        ver("média de 1 e 4 dias", 2.5, Fluxo.tempoMedio(List.of(rapido, lento)));
        ver("quem não terminou não entra na média", 1.0, Fluxo.tempoMedio(List.of(rapido, andando, naFila)));
        ver("ninguém terminou: zero, e não um erro", 0.0, Fluxo.tempoMedio(List.of(andando, naFila)));
        ver("parado há mais de 3 dias", List.of("C"),
                Fluxo.parados(List.of(lento, andando, novo, naFila), dia(14), 3));
        ver("exatamente 3 dias ainda não é parado", List.of(), Fluxo.parados(List.of(andando), dia(13), 3));
        ver("fila vazia", List.of(), Fluxo.parados(List.of(), dia(14), 3));
        System.out.println(certos + " de " + total);
    }
}
