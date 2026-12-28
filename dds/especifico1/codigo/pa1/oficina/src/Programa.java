/** Um programa na grade. */
public class Programa {
    static String montar(int hora, String nome, int minutos) {
        int fim = hora * 60 + minuto;
        return hora + "h00 às " + fim / 60 + "h" + "%02d".formatted(fim % 60) + " | " + nome;
    }
}
