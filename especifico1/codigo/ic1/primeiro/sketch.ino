// Primeiro programa no ESP32. O que você reconhece do Arduino?
const int PINO_LED = 19;
int voltas = 0;

void setup() {
  Serial.begin(115200);
  pinMode(PINO_LED, OUTPUT);
  Serial.println("ESP32 pronto");
}

void loop() {
  digitalWrite(PINO_LED, HIGH);
  delay(500);
  digitalWrite(PINO_LED, LOW);
  delay(500);
  voltas = voltas + 1;
  Serial.print("volta ");
  Serial.println(voltas);
}
