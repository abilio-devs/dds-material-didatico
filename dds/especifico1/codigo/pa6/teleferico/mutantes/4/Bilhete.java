/** Preço do teleférico, em centavos. */
public class Bilhete {
    private static final int INTEIRA = 3000;

    /** Até 5 anos, grátis. De 6 a 17 e de 60 em diante, meia. Ida e volta custa uma vez e meia a ida. */
    public static int preco(int idade, boolean idaEVolta) {
        if (idade < 0) {
            throw new IllegalArgumentException("idade negativa: " + idade);
        }
        int preco = INTEIRA;
        if (idade <= 5) {
            preco = 0;
        } else if (idade < 18 || idade >= 60) {
            preco = INTEIRA / 2;
        }
        if (idaEVolta && preco == INTEIRA) {
            preco = preco * 3 / 2;
        }
        return preco;
    }
}
