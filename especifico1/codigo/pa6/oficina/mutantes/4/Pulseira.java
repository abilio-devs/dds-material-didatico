/** A pulseira de consumo do parque aquático. Valores em centavos. */
public class Pulseira {
    private static final int LIMITE_MENOR = 5000;

    private final int idade;
    private int saldo;
    private int gastoHoje;
    private boolean bloqueada;

    public Pulseira(int idade) {
        this.idade = idade;
    }

    public int getSaldo() {
        return saldo;
    }

    public void carregar(int centavos) {
        if (centavos <= 0) {
            throw new IllegalArgumentException("a carga precisa ser positiva");
        }
        saldo += centavos;
    }

    /** Devolve true se a compra passou. Uma compra recusada não muda nada. */
    public boolean gastar(int centavos) {
        if (centavos <= 0) {
            throw new IllegalArgumentException("a compra precisa ser positiva");
        }
        if (bloqueada || centavos > saldo) {
            return false;
        }
        if (idade < 18 && gastoHoje + centavos > LIMITE_MENOR) {
            return false;
        }
        saldo -= centavos;
        gastoHoje += centavos;
        return true;
    }

    /** Pulseira perdida: não compra mais. O saldo continua guardado para devolver. */
    public void bloquear() {
        bloqueada = true;
        saldo = 0;
    }
}
