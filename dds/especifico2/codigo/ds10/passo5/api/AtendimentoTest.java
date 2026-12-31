package helpdesk;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import java.time.Clock;
import java.time.Instant;
import java.time.LocalDateTime;
import java.time.ZoneId;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.UUID;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.data.domain.Sort;

/** Testa o que o help desk faz, com dublês no lugar do banco. Não liga o Spring. */
class AtendimentoTest {
    private static final UUID CODIGO = UUID.fromString("7b0f6a52-3a1c-4c1e-9d55-0a4f2f1c9e10");
    private static final Conta ANA = new Conta("ana", "Ana", "{bcrypt}x", Papel.SOLICITANTE);
    private static final Conta BRUNO = new Conta("bruno", "Bruno", "{bcrypt}x", Papel.SOLICITANTE);
    private static final Conta CARLA = new Conta("carla", "Carla", "{bcrypt}x", Papel.TECNICO);
    private static final Conta DAVI = new Conta("davi", "Davi", "{bcrypt}x", Papel.COORDENACAO);

    private final Chamados chamados = mock(Chamados.class);
    private final Contas contas = mock(Contas.class);
    private final Passos passos = mock(Passos.class);
    private final List<Object> fatos = new ArrayList<>();
    private final Clock relogio = Clock.fixed(Instant.parse("2027-09-28T13:00:00.123Z"), ZoneId.of("America/Sao_Paulo"));
    private final Atendimento atendimento = new Atendimento(chamados, contas, passos,
            new Triagens("2027-11-22", "2027-11-26"), fatos::add, relogio);

    @BeforeEach
    void todosTemConta() {
        for (Conta conta : List.of(ANA, BRUNO, CARLA, DAVI)) {
            when(contas.findByUsuario(conta.getUsuario())).thenReturn(Optional.of(conta));
        }
        when(chamados.save(any(Chamado.class))).thenAnswer(pedido -> pedido.getArgument(0));
    }

    private static NovoChamado novo(boolean salaInteira, boolean impede) {
        return new NovoChamado("105", "O projetor não liga", salaInteira, impede, CODIGO);
    }

    @Test
    void abreComPrioridadePrazoEDono() {
        ChamadoResposta aberto = atendimento.abrir(novo(false, true), "ana");
        assertEquals("média", aberto.prioridade());
        assertEquals(LocalDateTime.parse("2027-09-28T10:00:00"), aberto.abertoEm());
        assertEquals(LocalDateTime.parse("2027-09-29T10:00:00"), aberto.venceEm());
        assertEquals("Ana", aberto.abertoPor());
    }

    @Test
    void oMesmoCodigoNaoAbreDois() {
        Chamado existente = new Chamado("105", "O projetor não liga", "média",
                LocalDateTime.parse("2027-09-28T09:59:00"), ANA, CODIGO);
        when(chamados.findByCodigoAndAbertoPor(CODIGO, ANA)).thenReturn(Optional.of(existente));
        ChamadoResposta resposta = atendimento.abrir(novo(false, true), "ana");
        assertEquals(existente.getAbertoEm(), resposta.abertoEm());
        verify(chamados, never()).save(any());
        assertEquals(List.of(), fatos);
    }

    @Test
    void depoisDoPrazoEstaAtrasado() {
        when(chamados.findById(41)).thenReturn(Optional.of(new Chamado("Lab 2", "Sem internet", "alta",
                LocalDateTime.parse("2027-09-28T07:59:59"), null, null)));
        assertTrue(atendimento.mostrar(41, "carla").atrasado());
    }

    @Test
    void assumirOQueNaoExisteAvisa() {
        when(chamados.findById(900)).thenReturn(Optional.empty());
        assertThrows(ChamadoNaoExiste.class, () -> atendimento.assumir(900, "carla"));
    }

    private void existeOChamado41DoBruno() {
        when(chamados.findById(41)).thenReturn(Optional.of(new Chamado("Lab 2", "Sem internet", "alta",
                LocalDateTime.parse("2027-09-28T09:00:00"), BRUNO, null)));
    }

    @Test
    void oChamadoDosOutrosRespondeComoSeNaoExistisse() {
        existeOChamado41DoBruno();
        assertEquals("Lab 2", atendimento.mostrar(41, "bruno").sala());
        String aviso = assertThrows(ChamadoNaoExiste.class, () -> atendimento.mostrar(41, "ana")).getMessage();
        assertEquals("O chamado 41 não existe.", aviso);
    }

    @Test
    void aListaDeQuemPedeSoTemOsSeus() {
        atendimento.listar("ana");
        verify(chamados).findByAbertoPor(eq(ANA), any());
        verify(chamados, never()).findAll(any(Sort.class));
    }

    @Test
    void aCoordenacaoAcompanhaSemONomeDeQuemPediu() {
        existeOChamado41DoBruno();
        assertEquals("Bruno", atendimento.mostrar(41, "carla").abertoPor());
        assertNull(atendimento.mostrar(41, "davi").abertoPor());
    }

    @Test
    void oCodigoDeOutraPessoaNaoMostraOChamadoDela() {
        when(chamados.findByCodigoAndAbertoPor(CODIGO, BRUNO)).thenReturn(Optional.of(new Chamado("Lab 2",
                "Problema do Bruno", "alta", LocalDateTime.parse("2027-09-28T09:00:00"), BRUNO, CODIGO)));
        assertEquals("O projetor não liga", atendimento.abrir(novo(false, true), "ana").problema());
    }

    @Test
    void cadaMudancaViraUmFato() {
        existeOChamado41DoBruno();
        atendimento.assumir(41, "carla");
        atendimento.resolver(41, "carla");
        assertEquals(List.of(Acao.ASSUMIDO, Acao.RESOLVIDO),
                fatos.stream().map(fato -> ((ChamadoMudou) fato).acao()).toList());
    }
}
