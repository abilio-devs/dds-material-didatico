/** Confere o Colmeia.java. */
public class ConfereColmeia {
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
        ver("tudo preenchido", "{\"nome\":\"Rainha Sul\",\"quilos\":12.5,\"florada\":true}",
                Colmeia.json("Rainha Sul", 12.5, true));
        ver("sem nome", "{\"nome\":null,\"quilos\":0.0,\"florada\":false}", Colmeia.json(null, 0, false));
        ver("aspas no nome", "{\"nome\":\"A \\\"Brava\\\"\",\"quilos\":3.0,\"florada\":true}",
                Colmeia.json("A \"Brava\"", 3, true));
        ver("barra no nome", "{\"nome\":\"Norte\\\\2\",\"quilos\":3.0,\"florada\":true}",
                Colmeia.json("Norte\\2", 3, true));
        System.out.println(certos + " de " + total);
    }
}
