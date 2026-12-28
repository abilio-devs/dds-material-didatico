import java.util.ArrayList;
import java.util.List;

/** Confere o exercício 17. Crie a classe Votos. */
public class ConfereVotos {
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
        conferir("vence o Pixel", "Pixel",
                Votos.vencedor(new ArrayList<>(List.of("Pixel", "Bit", "Pixel", "Byte", "Pixel"))));
        conferir("empate", "empate", Votos.vencedor(new ArrayList<>(List.of("Bit", "Byte", "Byte", "Bit"))));
        conferir("um voto só", "Bit", Votos.vencedor(new ArrayList<>(List.of("Bit"))));
        conferir("empate só no segundo lugar", "Bit",
                Votos.vencedor(new ArrayList<>(List.of("Bit", "Byte", "Bit", "Pixel"))));
        conferir("urna vazia", "sem votos", Votos.vencedor(new ArrayList<>()));
        System.out.println(certos + " de " + total + " certos");
    }
}
