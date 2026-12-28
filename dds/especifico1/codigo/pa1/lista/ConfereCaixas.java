/** Confere o exercício 17. Crie a classe Caixas. */
public class ConfereCaixas {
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
        conferir("30 ovos", 3, Caixas.cheias(30, 10));
        conferir("38 ovos, caixas cheias", 3, Caixas.cheias(38, 10));
        conferir("38 ovos, sobram", 8, Caixas.sobra(38, 10));
        conferir("cabem todos? não", false, Caixas.cabeCerto(38, 10));
        conferir("cabem todos? sim", true, Caixas.cabeCerto(40, 10));
        System.out.println(certos + " de " + total + " certos");
    }
}
