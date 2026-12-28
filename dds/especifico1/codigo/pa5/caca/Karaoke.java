import java.util.ArrayList;

/** A fila de um karaokê. Tem cinco defeitos. */
public class Karaoke {
    private final ArrayList<String> fila = new ArrayList<>();
    private final ArrayList<Integer> notas = new ArrayList<>();

    /** Põe a pessoa no fim da fila. Cabem no máximo 5. */
    public boolean entrar(String nome) {
        if (fila.size() > 5) {
            return false;
        }
        fila.add(nome);
        return true;
    }

    /** Tira da fila e devolve quem canta agora, ou "ninguém" se a fila está vazia. */
    public String chamar() {
        String nome = fila.get(0);
        fila.remove(0);
        return nome;
    }

    /** Guarda uma nota de 0 a 10, digitada pelo público. */
    public void darNota(String digitado) {
        try {
            notas.add(Integer.parseInt(digitado));
        } catch (Exception e) {
        }
    }

    /** Quantas notas valeram até agora. */
    public int quantasNotas() {
        return notas.size();
    }

    /** A média das notas, com decimais, ou 0 se não há nenhuma. */
    public double media() {
        if (notas.isEmpty()) {
            return 0;
        }
        int soma = 0;
        for (int nota : notas) {
            soma += nota;
        }
        return soma / notas.size();
    }
}
