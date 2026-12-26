/** Preço do estacionamento, em centavos. */
public class Estacionamento {
    private static final int GRATIS_ATE = 15;
    private static final int TRES_HORAS = 180;
    private static final int PRECO_BASE = 1200;
    private static final int PRECO_HORA = 400;
    private static final int MAXIMO = 4000;

    /** Recebe os minutos. Hora começada conta inteira, e tempo negativo é recusado. */
    public static int preco(int minutos) {
        if (minutos < 0) {
            throw new IllegalArgumentException("tempo negativo: " + minutos);
        }
        if (minutos <= GRATIS_ATE) {
            return 0;
        }
        if (minutos <= TRES_HORAS + 10) {
            return PRECO_BASE;
        }
        int horasExtras = (minutos - TRES_HORAS + 59) / 60;
        return Math.min(PRECO_BASE + horasExtras * PRECO_HORA, MAXIMO);
    }
}
