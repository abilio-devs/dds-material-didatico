import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.LocalDateTime;
import java.time.temporal.ChronoUnit;
import java.util.List;

/** Liga o help desk no navegador. */
public class Ligar {
    public static void main(String[] args) throws IOException {
        Configuracao configuracao = new Configuracao(System.getenv());
        List<String> problemas = configuracao.problemas();
        if (!problemas.isEmpty()) {
            System.out.println("Não vou ligar assim:");
            problemas.forEach(problema -> System.out.println("- " + problema));
            System.exit(1);
        }
        Registro registro = configuracao.registroNaTela() ? new Registro() : new Registro(Path.of("registro.log"));
        HelpDesk desk = new HelpDesk(new AvisoNoRegistro(registro), escolherOndeGuardar(configuracao));
        Porteiro porteiro = configuracao.acessoSenha().isEmpty() ? null
                : new Porteiro(configuracao.acessoUsuario(), configuracao.acessoSenha());
        Servidor servidor = new Servidor(desk, new Tecnico("T03", "Carla"), registro,
                () -> LocalDateTime.now().truncatedTo(ChronoUnit.SECONDS),
                new InetSocketAddress(configuracao.endereco(), configuracao.porta()), porteiro);
        servidor.ligar();
        System.out.println("Ligado na porta " + servidor.getPorta() + ", "
                + (configuracao.abertoParaARede() ? "aberto para a rede." : "só para este computador.")
                + " Agora são " + LocalDateTime.now().truncatedTo(ChronoUnit.MINUTES) + ".");
    }

    /** Primeiro, as variáveis. Depois, o banco.properties. Sem nenhum dos dois, só na memória. */
    static Chamados escolherOndeGuardar(Configuracao configuracao) throws IOException {
        if (configuracao.temBanco()) {
            System.out.println("Guardando no banco das variáveis de ambiente.");
            return new ChamadosNoBanco(new Banco(configuracao.banco(), "app"));
        }
        Path segredo = Path.of("banco.properties");
        if (Files.exists(segredo)) {
            System.out.println("Guardando no banco do banco.properties.");
            return new ChamadosNoBanco(new Banco(segredo, "app"));
        }
        System.out.println("Sem banco: guardando só na memória.");
        return new ChamadosNaMemoria();
    }
}
