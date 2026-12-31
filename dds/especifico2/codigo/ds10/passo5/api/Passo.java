package helpdesk;

import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import java.time.LocalDateTime;

/** Uma linha da história de um chamado. */
@Entity
public class Passo {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;
    private Integer chamado;
    @Enumerated(EnumType.STRING)
    private Acao acao;
    private LocalDateTime quando;

    /** Só para o JPA. */
    protected Passo() {
    }

    public Passo(Integer chamado, Acao acao, LocalDateTime quando) {
        this.chamado = chamado;
        this.acao = acao;
        this.quando = quando;
    }

    public Acao getAcao() {
        return acao;
    }

    public LocalDateTime getQuando() {
        return quando;
    }
}
