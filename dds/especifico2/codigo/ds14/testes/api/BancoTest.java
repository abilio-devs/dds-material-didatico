package helpdesk;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;

import java.time.LocalDateTime;
import java.util.UUID;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.condition.EnabledIfEnvironmentVariable;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.transaction.annotation.Transactional;

/** O que só um PostgreSQL de verdade prova. Roda na esteira, com um banco vazio que ela mesma cria. */
@SpringBootTest
@EnabledIfEnvironmentVariable(named = "BANCO_DE_TESTE", matches = "sim")
@Transactional
class BancoTest {
    private static final LocalDateTime AGORA = LocalDateTime.parse("2027-11-08T10:00:00");

    @Autowired
    private Chamados chamados;
    @Autowired
    private Contas contas;
    @Autowired
    private Aparelhos aparelhos;

    private Conta conta(String usuario) {
        return contas.save(new Conta(usuario, "Teste", "{bcrypt}x", Papel.SOLICITANTE));
    }

    private Chamado chamado(LocalDateTime abertoEm, Conta quem) {
        return new Chamado("Lab 2", "Teste do banco", "alta", abertoEm, quem, UUID.randomUUID());
    }

    /** Se uma migração falhar, ou se faltar uma coluna, nem chega aqui. */
    @Test
    void oBancoVazioFicaPronto() {
        assertEquals(2, chamados.count());
    }

    @Test
    void osNomesSaemDosChamadosVelhosEEncerrados() {
        Conta ana = conta("ana");
        Chamado velho = chamado(AGORA.minusMonths(13), ana);
        velho.assumir(ana);
        velho.resolver();
        Integer encerrado = chamados.save(velho).getNumero();
        Integer aberto = chamados.save(chamado(AGORA.minusMonths(13), ana)).getNumero();
        chamados.flush();
        chamados.esquecerPessoas(AGORA.minusMonths(12));
        assertNull(donoNoBanco(encerrado));
        assertNotNull(donoNoBanco(aberto));
    }

    @Autowired
    private JdbcTemplate sql;

    /** Pergunta direto ao banco, sem passar pela memória do JPA. */
    private Integer donoNoBanco(Integer numero) {
        return sql.queryForObject("SELECT aberto_por FROM v2.chamado WHERE numero = ?", Integer.class, numero);
    }

    @Test
    void umAparelhoNaoTemDoisChamadosAndando() {
        Aparelho sensor = aparelhos.save(new Aparelho("Sensor", "Lab 2", Chaves.resumir("x")));
        chamados.saveAndFlush(Chamado.doAparelho(sensor, "Calor", "alta", AGORA));
        assertThrows(DataIntegrityViolationException.class,
                () -> chamados.saveAndFlush(Chamado.doAparelho(sensor, "Calor", "alta", AGORA)));
    }

    /** O mês vai da primeira à última meia-noite, e "lab 9 " é a mesma sala que "Lab 9". */
    @Test
    void oRelatorioContaCadaSalaNoMesCerto() {
        chamados.save(new Chamado("Lab 9", "Teste do banco", "alta", LocalDateTime.parse("2027-10-01T00:00:00"), null, null));
        chamados.save(new Chamado("lab 9 ", "Teste do banco", "baixa", LocalDateTime.parse("2027-10-31T23:59:59"), null, null));
        chamados.save(new Chamado("105", "Teste do banco", "baixa", LocalDateTime.parse("2027-10-15T10:00:00"), null, null));
        chamados.saveAndFlush(new Chamado("105", "Teste do banco", "alta", LocalDateTime.parse("2027-11-01T00:00:00"), null, null));
        var linhas = chamados.porSala(LocalDateTime.parse("2027-10-01T00:00:00"), LocalDateTime.parse("2027-11-01T00:00:00"));
        assertEquals(2, linhas.size());
        assertEquals(new SalaNoMes("105", 1, 0), linhas.get(1));
        assertEquals(2, linhas.get(0).chamados());
        assertEquals(1, linhas.get(0).altas());
    }
}
