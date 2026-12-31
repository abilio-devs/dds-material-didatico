package helpdesk;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;

/** Um sensor cadastrado. A sala vem daqui, e não da mensagem: ele só fala do lugar dele. */
@Entity
public class Aparelho {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;
    private String nome;
    private String sala;
    private String chave;
    private boolean ativo = true;

    /** Só para o JPA. */
    protected Aparelho() {
    }

    public Aparelho(String nome, String sala, String chave) {
        this.nome = nome;
        this.sala = sala;
        this.chave = chave;
    }

    public Integer getId() {
        return id;
    }

    public String getNome() {
        return nome;
    }

    public String getSala() {
        return sala;
    }

    /** O resumo da chave. A chave de verdade só existe no aparelho. */
    public String getChave() {
        return chave;
    }

    public boolean isAtivo() {
        return ativo;
    }

    public void desativar() {
        ativo = false;
    }
}
