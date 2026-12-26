// O que a estação precisa para se levantar sozinha. Complete e confira com o projeto resistencia.
#pragma once

// Quanto esperar antes de tentar de novo. Cada falha dobra a espera, até o máximo; um sorteio espalha as tentativas.
struct Espera {
  unsigned long base, maximo;              // ms
  int falhas = 0;
  unsigned long desde = 0, espera = 0;

  Espera(unsigned long base, unsigned long maximo) : base(base), maximo(maximo) {}

  bool pode(unsigned long agora) {         // pronta
    return agora - desde >= espera;
  }

  // sorteio: de 0 a 100. A espera fica entre a metade e o total do degrau: base, 2 x base, 4 x base...
  void falhou(unsigned long agora, int sorteio) {
    desde = agora;
    espera = base;
  }

  void deuCerto() {
  }
};

struct Mensagem {
  const char* topico;
  char texto[420];
};

// Guarda o que ainda não saiu. Sai na ordem em que entrou. Cheia, perde a mais velha e conta.
const int LUGARES = 60;

struct Fila {
  Mensagem itens[LUGARES];
  int inicio = 0, quantas = 0;
  unsigned long perdidas = 0;

  void guardar(const char* topico, const char* texto) {
    itens[0].topico = topico;
    snprintf(itens[0].texto, sizeof(itens[0].texto), "%s", texto);
    quantas = 1;
  }

  Mensagem* primeira() {                   // a mais velha, sem tirar; nullptr se está vazia
    return nullptr;
  }

  void tirar() {                           // só depois que ela saiu de verdade
  }
};

// O sensor que responde sempre a mesma coisa. Avisa depois de "limite" leituras iguais seguidas.
struct Parado {
  int limite, iguais = 0;
  float ultimo = NAN;

  Parado(int limite) : limite(limite) {}

  bool olhar(float valor) {
    return false;
  }
};
