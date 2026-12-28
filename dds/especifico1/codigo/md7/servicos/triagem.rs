// Só a regra, em Rust, para ler e comparar. Rode: rustc triagem.rs && ./triagem
#[derive(Debug)]
enum Prioridade {
    Alta,
    Media,
    Baixa,
}

fn triar(sala_inteira: bool, impede: bool) -> (Prioridade, u32) {
    match (sala_inteira, impede) {
        (true, _) => (Prioridade::Alta, 2),
        (false, true) => (Prioridade::Media, 24),
        (false, false) => (Prioridade::Baixa, 120),
    }
}

fn main() {
    for (sala, impede) in [(true, false), (false, true), (false, false)] {
        println!("{:?}", triar(sala, impede));
    }
}
