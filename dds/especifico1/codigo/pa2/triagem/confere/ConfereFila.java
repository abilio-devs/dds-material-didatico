import java.util.ArrayList;
import java.util.List;
import java.util.Map;

/** Confere o Passo 6. Rode: bash rodar.sh ConfereFila */
public class ConfereFila {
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
        ArrayList<String> prioridades = new ArrayList<>(List.of("baixa", "alta", "média", "média"));
        ArrayList<Integer> horas = new ArrayList<>(List.of(130, 1, 24, 25));
        ArrayList<String> salas = new ArrayList<>(List.of("Lab 2", "Biblioteca", "Lab 2", "105"));
        conferir("dois atrasados", 2, Fila.contarAtrasados(prioridades, horas));
        conferir("fila vazia", 0, Fila.contarAtrasados(new ArrayList<>(), new ArrayList<>()));
        conferir("por sala", Map.of("Lab 2", 2, "Biblioteca", 1, "105", 1), Fila.contarPorSala(salas));
        conferir("nenhuma sala", Map.of(), Fila.contarPorSala(new ArrayList<>()));
        System.out.println(certos + " de " + total + " certos");
    }
}
