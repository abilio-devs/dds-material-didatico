/** As iniciais de um nome, para o avatar do perfil. */
public class Iniciais {
    /** A primeira letra do primeiro e do último nome, em maiúsculas. Com um nome só, uma letra. Vazio, um "?". */
    public static String de(String nome) {
        String limpo = nome.strip();
        if (limpo.isEmpty()) {
            return "?";
        }
        String[] partes = limpo.split(" +");
        String iniciais = partes[0].substring(0, 1);
        if (partes.length > 0) {
            iniciais += partes[partes.length - 1].charAt(0);
        }
        return iniciais.toUpperCase();
    }
}
