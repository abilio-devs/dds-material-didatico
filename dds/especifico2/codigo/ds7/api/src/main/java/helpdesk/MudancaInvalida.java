package helpdesk;

/** O chamado existe, mas não está numa situação que aceite a mudança pedida. */
public class MudancaInvalida extends RuntimeException {
    public MudancaInvalida(String mensagem) {
        super(mensagem);
    }
}
