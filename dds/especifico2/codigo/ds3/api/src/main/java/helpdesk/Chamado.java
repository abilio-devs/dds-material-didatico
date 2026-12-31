package helpdesk;

import java.time.LocalDateTime;

/** Um pedido de ajuda. */
public class Chamado {
    private Integer numero;
    private String sala;
    private String problema;
    private String prioridade;
    private LocalDateTime abertoEm;
    private Situacao situacao;

    public Chamado(String sala, String problema, String prioridade, LocalDateTime abertoEm) {
        this.sala = sala;
        this.problema = problema;
        this.prioridade = prioridade;
        this.abertoEm = abertoEm;
        this.situacao = Situacao.ABERTO;
    }

    public LocalDateTime vencimento() {
        return abertoEm.plusHours(Regras.prazo(prioridade));
    }

    public boolean atrasado(LocalDateTime agora) {
        boolean esperando = situacao == Situacao.ABERTO || situacao == Situacao.EM_ATENDIMENTO;
        return esperando && agora.isAfter(vencimento());
    }

    public Integer getNumero() {
        return numero;
    }

    public String getSala() {
        return sala;
    }

    public String getProblema() {
        return problema;
    }

    public String getPrioridade() {
        return prioridade;
    }

    public LocalDateTime getAbertoEm() {
        return abertoEm;
    }

    public Situacao getSituacao() {
        return situacao;
    }
}
