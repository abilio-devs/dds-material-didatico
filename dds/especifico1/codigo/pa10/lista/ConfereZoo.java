/** Confere o Zoo.java. */
public class ConfereZoo {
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
        ver("a lista", 200, Zoo.codigo("GET", "/animais"));
        ver("um que existe", 200, Zoo.codigo("GET", "/animais/3"));
        ver("um que não existe", 404, Zoo.codigo("GET", "/animais/99"));
        ver("número que não é número", 404, Zoo.codigo("GET", "/animais/abc"));
        ver("animal novo", 201, Zoo.codigo("POST", "/animais"));
        ver("apagar a lista inteira", 405, Zoo.codigo("DELETE", "/animais"));
        ver("endereço que não existe", 404, Zoo.codigo("GET", "/plantas"));
        System.out.println(certos + " de " + total);
    }
}
