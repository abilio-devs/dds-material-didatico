package helpdesk;

/** O aparelho passou do combinado. Pode voltar daqui a pouco. */
public class PedidosDemais extends RuntimeException {
    public PedidosDemais() {
        super("Pedidos demais. Espere um minuto.");
    }
}
