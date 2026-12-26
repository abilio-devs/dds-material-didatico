import java.nio.file.Path;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;

/** Confere a classe Talentos. Apaga as inscrições que estiverem no esquema talentos. */
public class ConfereTalentos {
    public static void main(String[] args) throws Exception {
        Banco banco = new Banco(Path.of("banco.properties"), "talentos");
        limpar(banco, "inscrito");
        Talentos talentos = new Talentos(banco);
        conferir("dupla nova entra", true, talentos.inscreverDupla("Lia", "Caio", "mágica"));
        conferir("são dois inscritos", 2, talentos.quantos());
        conferir("o segundo já está em outra dupla", false, talentos.inscreverDupla("Rosa", "Caio", "dança"));
        conferir("a Rosa não ficou sozinha", 2, talentos.quantos());
        conferir("o primeiro já está em outra dupla", false, talentos.inscreverDupla("Lia", "Ivo", "canto"));
        conferir("a Rosa pode entrar depois", true, talentos.inscreverDupla("Rosa", "Ivo", "dança"));
        conferir("agora são quatro", 4, talentos.quantos());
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
