/** Confere o Sonda.java. */
public class ConfereSonda {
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
        ver("a primeira espera", 1, Sonda.espera(1));
        ver("dobra a cada vez", 8, Sonda.espera(4));
        ver("nunca passa de 30", 30, Sonda.espera(9));
        ver("503: vale tentar", true, Sonda.valeTentar(503, 1));
        ver("404: não adianta", false, Sonda.valeTentar(404, 1));
        ver("400: não adianta", false, Sonda.valeTentar(400, 1));
        ver("503 na quinta vez: desiste", false, Sonda.valeTentar(503, 5));
        System.out.println(certos + " de " + total);
    }
}
