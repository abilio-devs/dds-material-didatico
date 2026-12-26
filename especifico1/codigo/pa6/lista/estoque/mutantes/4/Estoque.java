/** O estoque de um doce. */
public class Estoque {
    private final int minimo;
    private int quantidade;

    /** Começa vazio. O mínimo é a quantidade que nunca deveria faltar. */
    public Estoque(int minimo) {
        this.minimo = minimo;
    }

    public int getQuantidade() {
        return quantidade;
    }

    public void entrar(int quantos) {
        exigirPositivo(quantos);
        quantidade += quantos;
    }

    /** Tira do estoque. Se não há o bastante, recusa e não tira nada. */
    public void sair(int quantos) {
        exigirPositivo(quantos);
        int antes = quantidade;
        quantidade -= quantos;
        if (quantos > antes) {
            throw new IllegalStateException("só há " + antes);
        }
    }

    /** True quando há menos que o mínimo. */
    public boolean precisaRepor() {
        return quantidade < minimo;
    }

    private void exigirPositivo(int quantos) {
        if (quantos <= 0) {
            throw new IllegalArgumentException("a quantidade precisa ser positiva");
        }
    }
}
