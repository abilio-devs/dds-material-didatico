import java.nio.file.Path;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.util.List;

/** Confere a classe Recordes. Apaga os recordes que estiverem no esquema recordes. */
public class ConfereRecordes {
    public static void main(String[] args) throws Exception {
        Banco banco = new Banco(Path.of("banco.properties"), "recordes");
        limpar(banco, "recorde");
        Recordes recordes = new Recordes(banco);
        conferir("quem nunca jogou tem 0", 0, recordes.pontos("ZED"));
        recordes.registrar("ANA", 300);
        conferir("primeiro recorde", 300, recordes.pontos("ANA"));
        recordes.registrar("ANA", 200);
        conferir("pontuação menor não apaga o recorde", 300, recordes.pontos("ANA"));
        recordes.registrar("ANA", 450);
        conferir("pontuação maior vira o recorde", 450, recordes.pontos("ANA"));
        recordes.registrar("D'AVI", 700);
        recordes.registrar("BIA", 100);
        conferir("os 2 primeiros", List.of("D'AVI", "ANA"), recordes.primeiros(2));
        conferir("pedir mais do que há", 3, recordes.primeiros(10).size());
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
