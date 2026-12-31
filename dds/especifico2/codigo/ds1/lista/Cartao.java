import java.time.LocalDate;

/** Um cartão do quadro. As datas ficam null enquanto não acontecem. */
public record Cartao(String id, LocalDate comecou, LocalDate terminou) {
}
