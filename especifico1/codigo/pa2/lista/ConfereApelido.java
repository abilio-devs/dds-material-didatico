/** Confere o exercício 16. Crie a classe Apelido. */
public class ConfereApelido {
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
        conferir("Lua7", true, Apelido.valido("Lua7"));
        conferir("três letras", true, Apelido.valido("Bia"));
        conferir("duas letras", false, Apelido.valido("Bi"));
        conferir("doze letras", true, Apelido.valido("capivaraveia"));
        conferir("treze letras", false, Apelido.valido("capivaraveloz"));
        conferir("com espaço", false, Apelido.valido("Rei Leo"));
        conferir("começa com número", false, Apelido.valido("7Lua"));
        System.out.println(certos + " de " + total + " certos");
    }
}
