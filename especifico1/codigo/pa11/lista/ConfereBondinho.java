import java.util.List;

/** Confere o Bondinho.java. */
public class ConfereBondinho {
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
        List<Integer> segundos = List.of(40, 55, 60, 61, -1);
        ver("quantos conseguiram em até 60", 3, Bondinho.conseguiram(segundos, 60));
        ver("desistência nunca conta", 4, Bondinho.conseguiram(segundos, 999));
        ver("4 de 5 em até 60: não", false, Bondinho.aprovado(segundos, 60, 4));
        ver("4 de 5 em até 61: sim", true, Bondinho.aprovado(segundos, 61, 4));
        ver("o mais demorado entre os que terminaram", 61, Bondinho.maisDemorado(segundos));
        System.out.println(certos + " de " + total);
    }
}
