import java.nio.file.Path;
import java.util.List;

/** Confere a classe Girias. Não muda nada no banco. */
public class ConfereGirias {
    private static int certos = 0;
    private static int total = 0;

    public static void main(String[] args) throws Exception {
        Girias girias = new Girias(new Banco(Path.of("banco.properties"), "girias"));
        conferir("no meio da palavra", List.of("dar mole"), girias.buscar("mol"));
        conferir("maiúscula ou minúscula", List.of("Moscar"), girias.buscar("mosc"));
        conferir("com apóstrofo", List.of("d'hora"), girias.buscar("d'h"));
        conferir("não existe", List.of(), girias.buscar("xyz"));
        conferir("injeção não funciona", List.of(), girias.buscar("' OR '1'='1"));
        conferir("busca vazia não traz tudo", List.of(), girias.buscar("  "));
        System.out.println(certos + " de " + total);
    }

    private static void conferir(String caso, Object esperado, Object veio) {
        total++;
        if (esperado.equals(veio)) {
            certos++;
            System.out.println("certo  " + caso);
        } else {
            System.out.println("ERRADO " + caso + ": esperado " + esperado + ", veio " + veio);
        }
    }
}
