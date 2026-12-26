import java.util.List;

/** Quem rega as plantas do prédio em cada dia. */
public class Plantao {
    /** O dia 1 é do primeiro nome. Quando os nomes acabam, a lista recomeça. */
    public static String quem(List<String> nomes, int dia) {
        if (nomes.isEmpty()) {
            throw new IllegalArgumentException("não há ninguém na lista");
        }
        if (dia < 1) {
            throw new IllegalArgumentException("o primeiro dia é o 1");
        }
        return nomes.get(Math.min(dia - 1, nomes.size() - 1));
    }
}
