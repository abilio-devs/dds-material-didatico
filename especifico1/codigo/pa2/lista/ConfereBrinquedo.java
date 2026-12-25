/** Confere o exercício 6. Crie a classe Brinquedo. */
public class ConfereBrinquedo {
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
        conferir("1,40 m, sem adulto", "entra", Brinquedo.entrada(140, false));
        conferir("1,39 m, sem adulto", "só com adulto", Brinquedo.entrada(139, false));
        conferir("1,39 m, com adulto", "entra", Brinquedo.entrada(139, true));
        conferir("1,20 m, com adulto", "entra", Brinquedo.entrada(120, true));
        conferir("1,19 m, com adulto", "não entra", Brinquedo.entrada(119, true));
        System.out.println(certos + " de " + total + " certos");
    }
}
