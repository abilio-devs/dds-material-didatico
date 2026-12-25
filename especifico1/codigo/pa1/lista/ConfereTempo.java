/** Confere o exercício 7. Crie a classe Tempo. */
public class ConfereTempo {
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
        conferir("2 h e 15 min em minutos", 135, Tempo.emMinutos(2, 15));
        conferir("0 h e 40 min em minutos", 40, Tempo.emMinutos(0, 40));
        conferir("135 min", "2 h 15 min", Tempo.porExtenso(135));
        conferir("120 min", "2 h 0 min", Tempo.porExtenso(120));
        conferir("59 min", "0 h 59 min", Tempo.porExtenso(59));
        System.out.println(certos + " de " + total + " certos");
    }
}
