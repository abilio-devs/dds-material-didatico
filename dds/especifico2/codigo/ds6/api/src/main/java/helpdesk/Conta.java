package helpdesk;

import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;

/** Quem usa o sistema. O campo senha guarda o embaralhado, e nunca a senha. */
@Entity
public class Conta {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;
    private String usuario;
    private String nome;
    private String senha;
    @Enumerated(EnumType.STRING)
    private Papel papel;

    /** Só para o JPA. */
    protected Conta() {
    }

    public Conta(String usuario, String nome, String senha, Papel papel) {
        this.usuario = usuario;
        this.nome = nome;
        this.senha = senha;
        this.papel = papel;
    }

    public String getUsuario() {
        return usuario;
    }

    public String getNome() {
        return nome;
    }

    public String getSenha() {
        return senha;
    }

    public Papel getPapel() {
        return papel;
    }
}
