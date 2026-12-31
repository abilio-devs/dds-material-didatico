package brinquedoteca;

import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotNull;

/** O pedido para levar um brinquedo para casa. */
public record Emprestimo(
        @NotNull(message = "Diga por quantos dias")
        @Min(value = 1, message = "É pelo menos 1 dia")
        @Max(value = 14, message = "São no máximo 14 dias")
        Integer dias) {
}
