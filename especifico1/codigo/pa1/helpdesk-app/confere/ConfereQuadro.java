/** Confere as três classes do quadro. Rode: bash rodar.sh ConfereQuadro */
public class ConfereQuadro {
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
        conferir("cabeçalho", "== Help desk | Escola do Bairro | 24/05/2027 ==",
                Cabecalho.montar("Escola do Bairro", "24/05/2027"));
        conferir("cabeçalho de outra escola", "== Help desk | Escola Sol | 01/06/2027 ==",
                Cabecalho.montar("Escola Sol", "01/06/2027"));
        conferir("cartão", "#41 | Lab 2 | Sem internet | 2 h", Cartao.montar(41, "Lab 2", "Sem internet", 2));
        conferir("outro cartão", "#7 | 105 | Projetor sem som | 24 h",
                Cartao.montar(7, "105", "Projetor sem som", 24));
        conferir("resumo", "abertos: 3 | atrasados: 1 | no prazo: 2", Resumo.montar(3, 1));
        conferir("resumo sem atraso", "abertos: 5 | atrasados: 0 | no prazo: 5", Resumo.montar(5, 0));
        System.out.println(certos + " de " + total + " certos");
    }
}
