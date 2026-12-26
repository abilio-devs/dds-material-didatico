/** Calcula o preço do estacionamento, em centavos. */
public class Estacionamento {
    private static final int GRATIS_ATE = 15;
    private static final int TRES_HORAS = 180;
    private static final int TOLERANCIA = 10;
    private static final int PRECO_BASE = 1200;
    private static final int PRECO_HORA = 400;

    /** Devolve o valor a pagar pelo tempo de permanência, em minutos. */
    public static int preco(int minutos) {
        // trata entradas inválidas de forma segura
        if (minutos < 0) {
            return 0;
        }
        // período gratuito
        if (minutos < GRATIS_ATE) {
            return 0;
        }
        // valor base, com tolerância para o cliente
        if (minutos <= TRES_HORAS + TOLERANCIA) {
            return PRECO_BASE;
        }
        // horas adicionais
        int horasExtras = (minutos - TRES_HORAS) / 60;
        return PRECO_BASE + horasExtras * PRECO_HORA;
    }
}
