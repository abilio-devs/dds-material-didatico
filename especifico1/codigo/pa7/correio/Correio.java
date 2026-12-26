import java.io.IOException;
import java.nio.file.Path;
import java.sql.Connection;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;

/** Mostra o bilhete de quem tem o código. CUIDADO: esta versão tem uma falha de segurança de propósito. */
public class Correio {
    public static void main(String[] args) throws IOException, SQLException {
        Banco banco = new Banco(Path.of("banco.properties"), "correio");
        String codigo = IO.readln("Código do bilhete: ");
        String sql = "SELECT para, texto FROM bilhete WHERE codigo = '" + codigo + "'";
        System.out.println(sql);
        try (Connection conexao = banco.abrir();
             Statement comando = conexao.createStatement();
             ResultSet linhas = comando.executeQuery(sql)) {
            while (linhas.next()) {
                System.out.println("Para " + linhas.getString("para") + ": " + linhas.getString("texto"));
            }
        }
    }
}
