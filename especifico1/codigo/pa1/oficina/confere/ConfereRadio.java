/** Confere a Oficina. Rode: bash rodar.sh ConfereRadio */
public class ConfereRadio {
    static int certos = 0;
    static int total = 0;

    static void conferir(String caso, Object esperado, Object veio) {
        total++;
        if (esperado.equals(veio)) {
            certos++;
            System.out.println("certo   " + caso);
        } else {
            System.out.println("ERRADO  " + caso + ": esperava <" + esperado + ">, veio <" + veio + ">");
        }
    }

    public static void main(String[] args) {
        conferir("vinheta", "*** Rádio Praça 87,9 FM ***", Vinheta.montar("Rádio Praça", "87,9"));
        conferir("programa de 1 h e meia", "8h00 às 9h30 | Bom dia, vizinho",
                Programa.montar(8, "Bom dia, vizinho", 90));
        conferir("programa de 1 h", "18h00 às 19h00 | Forró da tarde",
                Programa.montar(18, "Forró da tarde", 60));
        conferir("aviso", "AVISO: mutirão no sábado (na portaria)",
                Aviso.montar("mutirão no sábado", "na portaria"));
        System.out.println(certos + " de " + total + " certos");
    }
}
