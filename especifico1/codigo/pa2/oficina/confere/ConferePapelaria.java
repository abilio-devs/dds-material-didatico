/** Confere a Oficina. Rode: bash rodar.sh ConferePapelaria */
public class ConferePapelaria {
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
        conferir("10 páginas", 50, Tabela.precoDaPagina(10));
        conferir("11 páginas", 40, Tabela.precoDaPagina(11));
        conferir("50 páginas", 40, Tabela.precoDaPagina(50));
        conferir("51 páginas", 30, Tabela.precoDaPagina(51));
        conferir("11 páginas, preto e branco", 440, Tabela.total(11, false));
        conferir("11 páginas, colorido", 1320, Tabela.total(11, true));
        conferir("em reais", "R$ 12,50", Tabela.emReais(1250));
        conferir("cinco centavos", "R$ 3,05", Tabela.emReais(305));
        System.out.println(certos + " de " + total + " certos");
    }
}
