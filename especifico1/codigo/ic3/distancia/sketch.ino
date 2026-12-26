// Mede a distância com o som. Falta tratar o que acontece quando o eco não volta.
const int PINO_TRIG = 25;
const int PINO_ECHO = 26;

void setup() {
  Serial.begin(115200);
  pinMode(PINO_TRIG, OUTPUT);
  pinMode(PINO_ECHO, INPUT);
}

float medirDistancia() {
  digitalWrite(PINO_TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(PINO_TRIG, HIGH);     // o "grito" dura 10 microssegundos
  delayMicroseconds(10);
  digitalWrite(PINO_TRIG, LOW);
  unsigned long tempo = pulseIn(PINO_ECHO, HIGH, 30000);   // desiste em 30 ms
  return tempo / 58.0;
}

void loop() {
  delay(1000);
  Serial.printf("%.1f cm\n", medirDistancia());
}
