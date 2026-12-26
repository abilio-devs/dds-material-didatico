/** Taxa da mala despachada, em centavos. */
public class Bagagem {
    /** Até 23 kg, sem taxa. Acima de 23 e até 32 kg, R$ 100. Acima de 32 kg, a mala não embarca. */
    public static int taxa(int gramas) {
        if (gramas <= 0) {
            throw new IllegalArgumentException("peso inválido: " + gramas);
        }
        if (gramas >= 32000) {
            throw new IllegalArgumentException("a mala não embarca: " + gramas);
        }
        if (gramas > 23000) {
            return 10000;
        }
        return 0;
    }
}
