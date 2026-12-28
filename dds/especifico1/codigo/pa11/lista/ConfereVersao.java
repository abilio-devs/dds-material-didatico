import java.util.List;

/** Confere o Versao.java. */
public class ConfereVersao {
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
        ver("correção", "1.4.3", Versao.proxima("1.4.2", "correcao"));
        ver("novidade zera a correção", "1.5.0", Versao.proxima("1.4.2", "novidade"));
        ver("quebra zera as duas", "2.0.0", Versao.proxima("1.4.2", "quebra"));
        ver("dez não é um e zero", "1.10.0", Versao.proxima("1.9.7", "novidade"));
        ver("a mais nova", "1.10.0", Versao.maisNova(List.of("1.9.3", "1.10.0", "1.2.12")));
        ver("a mais nova, pela correção", "2.0.11", Versao.maisNova(List.of("2.0.2", "2.0.11", "1.99.99")));
        System.out.println(certos + " de " + total);
    }
}
