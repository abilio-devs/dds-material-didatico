import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertNull;

import java.time.LocalDateTime;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

/** O que se espera de qualquer lugar que guarde chamados. Cada lugar tem a sua classe de teste, que herda desta. */
abstract class ContratoDosChamados {
    static final LocalDateTime OITO = LocalDateTime.of(2027, 3, 8, 8, 0);

    final Tecnico carla = new Tecnico("T03", "Carla");
    Chamados chamados;

    /** Entrega um lugar vazio, pronto para o teste. */
    abstract Chamados criarVazio() throws Exception;

    @BeforeEach
    void comecarVazio() throws Exception {
        chamados = criarVazio();
    }

    Chamado guardar(String problema) {
        Chamado chamado = new Chamado(chamados.novoNumero(), "Lab 2", problema, "alta", OITO);
        chamados.inserir(chamado);
        return chamado;
    }

    @Test
    void osNumerosNaoSeRepetem() {
        assertNotEquals(chamados.novoNumero(), chamados.novoNumero());
    }

    @Test
    void numeroQueNaoExisteDaNull() {
        assertNull(chamados.buscar(9999));
    }

    @Test
    void voltaComoFoiGuardado() {
        Chamado guardado = guardar("Sem internet");

        Chamado lido = chamados.buscar(guardado.getNumero());

        assertEquals("Lab 2", lido.getSala());
        assertEquals("Sem internet", lido.getProblema());
        assertEquals("alta", lido.getPrioridade());
        assertEquals(OITO, lido.getAbertoEm());
        assertEquals(Situacao.ABERTO, lido.getSituacao());
        assertNull(lido.getTecnico());
    }

    @Test
    void apostrofoEAspasSaoSoTexto() {
        Chamado guardado = guardar("Caixa d'água \"vazando\"; -- urgente");

        assertEquals("Caixa d'água \"vazando\"; -- urgente", chamados.buscar(guardado.getNumero()).getProblema());
    }

    @Test
    void listaNaOrdemDosNumeros() {
        Chamado primeiro = guardar("Som");
        Chamado segundo = guardar("Imagem");

        assertEquals(2, chamados.listar().size());
        assertEquals(primeiro.getNumero(), chamados.listar().get(0).getNumero());
        assertEquals(segundo.getNumero(), chamados.listar().get(1).getNumero());
    }

    @Test
    void oTipoVoltaComOPrazoDele() {
        Chamado conta = new ChamadoDeConta(chamados.novoNumero(), "105", "Senha", "baixa", OITO);
        chamados.inserir(conta);

        assertEquals("conta", chamados.buscar(conta.getNumero()).tipo());
        assertEquals(4, chamados.buscar(conta.getNumero()).prazoEmHoras());
    }

    @Test
    void guardaASituacaoOTecnicoEOHistorico() {
        Chamado chamado = guardar("Sem internet");
        chamado.assumir(carla);
        chamado.resolver(carla, OITO.plusHours(1));
        chamado.recusar("Caiu de novo");
        chamados.atualizar(chamado);
        chamados.atualizar(chamado);

        Chamado lido = chamados.buscar(chamado.getNumero());

        assertEquals(Situacao.EM_ATENDIMENTO, lido.getSituacao());
        assertEquals("Carla", lido.getTecnico().getNome());
        assertEquals(OITO.plusHours(1), lido.getResolvidoEm());
        assertEquals(1, lido.getHistorico().size());
        assertEquals("Caiu de novo", lido.getHistorico().get(0).getTexto());
    }
}
