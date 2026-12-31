package cardapio;

/** Um prato, como a cozinha o conhece. O custo é segredo da casa. Os valores são em centavos. */
public record Prato(int numero, String nome, int preco, int custo) {
}
