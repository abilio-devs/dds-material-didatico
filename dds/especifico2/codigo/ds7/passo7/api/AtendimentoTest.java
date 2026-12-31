package helpdesk;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import java.time.Clock;
import java.time.Instant;
import java.time.LocalDateTime;
import java.time.ZoneId;
import java.util.Optional;
import java.util.UUID;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

/** Testa o que o help desk faz, com dublês no lugar do banco. Não liga o Spring. */
class AtendimentoTest {
    private static final UUID CODIGO = UUID.fromString("7b0f6a52-3a1c-4c1e-9d55-0a4f2f1c9e10");
    private static final Conta ANA = new Conta("ana", "Ana", "{bcrypt}x", Papel.SOLICITANTE);

    private final Chamados chamados = mock(Chamados.class);
    private final Contas contas = mock(Contas.class);
    private final Clock relogio = Clock.fixed(Instant.parse("2027-09-28T13:00:00.123Z"), ZoneId.of("America/Sao_Paulo"));
    private final Atendimento atendimento = new Atendimento(chamados, contas, relogio);

    @BeforeEach
    void aAnaTemConta() {
        when(contas.findByUsuario("ana")).thenReturn(Optional.of(ANA));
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
    void depoisDoPrazoEstaAtrasado() {
        when(chamados.findById(41)).thenReturn(Optional.of(new Chamado("Lab 2", "Sem internet", "alta",
                LocalDateTime.parse("2027-09-28T07:59:59"), null, null)));
        assertTrue(atendimento.mostrar(41).atrasado());
    }

    @Test
    void assumirOQueNaoExisteAvisa() {
        when(chamados.findById(900)).thenReturn(Optional.empty());
        assertThrows(ChamadoNaoExiste.class, () -> atendimento.assumir(900, "ana"));
    }

    // Falta um teste, e é seu: o mesmo código, mandado de novo, não abre dois.
}
