import java.nio.file.Path;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;

/** Confere a classe Viveiro. Apaga o que estiver no esquema viveiro. */
public class ConfereViveiro {
    public static void main(String[] args) throws Exception {
        Banco banco = new Banco(Path.of("banco.properties"), "viveiro");
        limpar(banco, "entrega, muda");
        Viveiro viveiro = new Viveiro(banco);
        conferir("espécie que não existe tem 0", 0, viveiro.estoque("ipê"));
        viveiro.receber("ipê", 4);
        viveiro.receber("ipê", 1);
        viveiro.receber("pau-d'arco", 10);
        conferir("as chegadas somam", 5, viveiro.estoque("ipê"));
        conferir("entrega 2 ao M1", true, viveiro.entregar("M1", "ipê", 2));
        conferir("sobram 3", 3, viveiro.estoque("ipê"));
        conferir("M1 levaria 4 no total: recusa", false, viveiro.entregar("M1", "ipê", 2));
        conferir("a recusa não tira do estoque", 3, viveiro.estoque("ipê"));
        conferir("o limite soma as espécies", false, viveiro.entregar("M1", "pau-d'arco", 2));
        conferir("M1 completa 3", true, viveiro.entregar("M1", "pau-d'arco", 1));
        conferir("M2 leva 3 e zera", true, viveiro.entregar("M2", "ipê", 3));
        conferir("não há mais ipê", false, viveiro.entregar("M3", "ipê", 1));
        conferir("M3 não ficou com nada anotado", 0, viveiro.levou("M3"));
        conferir("M1 levou 3", 3, viveiro.levou("M1"));
        System.out.println(certos + " de " + total);
    }

    private static int certos = 0;
    private static int total = 0;

    private static void conferir(String caso, Object esperado, Object veio) {
        total++;
        if (esperado.equals(veio)) {
            certos++;
            System.out.println("certo  " + caso);
        } else {
            System.out.println("ERRADO " + caso + ": esperado " + esperado + ", veio " + veio);
        }
    }

    private static void limpar(Banco banco, String tabelas) throws SQLException {
        try (Connection conexao = banco.abrir();
             PreparedStatement comando = conexao.prepareStatement("TRUNCATE " + tabelas)) {
            comando.executeUpdate();
        }
    }
}
