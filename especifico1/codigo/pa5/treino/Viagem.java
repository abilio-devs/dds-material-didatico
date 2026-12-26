/** Treino do depurador: a soma está errada, e nada aparece na tela. */
public class Viagem {
    static int totalDeKm(int[] trechos) {
        int total = 0;
        int maior = 0;
        for (int i = 1; i < trechos.length; i++) {
            if (trechos[i] > maior) {
                maior = trechos[i];
            }
            total += trechos[i];
        }
        return total;
    }

    public static void main(String[] args) {
        int[] trechos = {120, 80, 45};
        System.out.println("Total: " + totalDeKm(trechos) + " km");
    }
}
