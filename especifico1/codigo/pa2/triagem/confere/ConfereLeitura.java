/** Confere o Passo 5. Rode: bash rodar.sh ConfereLeitura */
public class ConfereLeitura {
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

    public static void main(String[] args) {
        conferir("3", true, Leitura.ehInteiro("3"));
        conferir("130", true, Leitura.ehInteiro("130"));
        conferir("vazio", false, Leitura.ehInteiro(""));
        conferir("três", false, Leitura.ehInteiro("três"));
        conferir("12a", false, Leitura.ehInteiro("12a"));
        conferir("-5", false, Leitura.ehInteiro("-5"));
        conferir("sete algarismos", false, Leitura.ehInteiro("1234567"));
        System.out.println(certos + " de " + total + " certos");
    }
}
