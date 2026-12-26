/** Confere o Balsa.java. */
public class ConfereBalsa {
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
        ver("dois campos", java.util.Map.of("saida", "7h", "veiculo", "moto"), Balsa.ler("saida=7h&veiculo=moto"));
        ver("o + é um espaço", java.util.Map.of("porto", "Ilha Grande"), Balsa.ler("porto=Ilha+Grande"));
        ver("acento codificado", java.util.Map.of("porto", "São Tomé"), Balsa.ler("porto=S%C3%A3o%20Tom%C3%A9"));
        ver("valor vazio", java.util.Map.of("placa", ""), Balsa.ler("placa="));
        ver("o = dentro do valor", java.util.Map.of("obs", "a=b"), Balsa.ler("obs=a=b"));
        ver("nada", java.util.Map.of(), Balsa.ler(""));
        System.out.println(certos + " de " + total);
    }
}
