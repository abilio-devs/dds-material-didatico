// Capítulo EL7: a estação lê luz e temperatura e converte em unidade física.
// ESP32 DevKitC no Cirkit Designer, programado em Arduino (C++).
//
// Ligações:
//   Módulo LDR: VCC -> 3V3, GND -> GND, AO -> GPIO 34
//   Módulo NTC: VCC -> 3V3, GND -> GND, OUT -> GPIO 35
//   LED: anodo -> GPIO 25; catodo -> resistor de 220 ohms -> GND

const int PINO_LUZ = 34;    // ADC1: funciona mesmo com o Wi-Fi ligado
const int PINO_TEMP = 35;   // ADC1
const int PINO_LED = 25;    // saída PWM

const float V_REF = 3.3;    // tensão que corresponde ao 4095 (V)
const int MAXIMO = 4095;    // 12 bits: leituras de 0 a 4095
const float BETA = 3950.0;  // constante B do NTC (datasheet)

const int ESCURO = 150;     // troque pelas leituras da SUA calibração
const int CLARO = 3900;

float bruto_para_volts(int bruto) {
  return bruto * V_REF / MAXIMO;  // V_REF é float: a conta toda vira float
}

float luz_pct(int bruto) {
  float pct = (bruto - ESCURO) * 100.0 / (CLARO - ESCURO);
  if (pct < 0) {
    return 0.0;
  }
  if (pct > 100) {
    return 100.0;
  }
  return pct;
}

float ntc_celsius(int bruto) {
  if (bruto <= 0 || bruto >= MAXIMO) {
    return NAN;  // fio solto ou em curto: sem resposta
  }
  float razao = (float) bruto / (MAXIMO - bruto);  // R do NTC ÷ 10 kΩ
  float kelvin = 1.0 / (log(razao) / BETA + 1.0 / 298.15);
  return kelvin - 273.15;
}

void setup() {
  Serial.begin(115200);
  pinMode(PINO_LED, OUTPUT);
  Serial.println("bruto_luz,bruto_temp,volts_luz,luz_pct,temp_c");
}

void loop() {
  int bruto_luz = analogRead(PINO_LUZ);
  int bruto_temp = analogRead(PINO_TEMP);

  float volts = bruto_para_volts(bruto_luz);
  float luz = luz_pct(bruto_luz);
  float temp = ntc_celsius(bruto_temp);

  // O caminho de volta: quanto mais escuro, mais forte o LED (0 a 255).
  int brilho = (int) ((100.0 - luz) * 255 / 100);
  analogWrite(PINO_LED, brilho);

  Serial.print(bruto_luz);
  Serial.print(",");
  Serial.print(bruto_temp);
  Serial.print(",");
  Serial.print(volts, 3);
  Serial.print(",");
  Serial.print(luz, 1);
  Serial.print(",");
  Serial.println(temp, 1);

  delay(2000);  // uma amostra a cada 2 s: sobra para temperatura de sala
}
