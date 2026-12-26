import java.util.List;

/** Confere o Triagem.java. */
public class ConfereTriagem {
    private static int certos;
    private static int total;

    static void ver(String nome, Object esperado, Object veio) {
        total++;
        if (esperado.equals(veio)) {
            certos++;
            System.out.println("ok: " + nome);
        } else {
            System.out.println("FALTA: " + nome + ": esperava " + esperado + " e veio " + veio);
        }
    }

    public static void main(String[] args) {
        ver("o que impede barra a versão", false, Triagem.podeSair(List.of("detalhe", "impede")));
        ver("atrapalha não barra", true, Triagem.podeSair(List.of("detalhe", "atrapalha", "atrapalha")));
        ver("nenhum defeito", true, Triagem.podeSair(List.of()));
        ver("três que atrapalham já barram", false, Triagem.podeSair(List.of("atrapalha", "atrapalha", "atrapalha")));
        ver("na ordem de conserto", List.of("impede", "atrapalha", "detalhe", "detalhe"),
                Triagem.ordenar(List.of("detalhe", "impede", "detalhe", "atrapalha")));
        ver("sem mudar quem empata", List.of("atrapalha", "detalhe"), Triagem.ordenar(List.of("atrapalha", "detalhe")));
        System.out.println(certos + " de " + total);
    }
}
