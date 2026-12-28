// Descobre como este módulo de relé se comporta. Anote antes de ligar qualquer coisa nele.
const int PINO_RELE = 23;

void setup() {
  Serial.begin(115200);
  Serial.println("pino solto: qual LED esta aceso?");
  delay(3000);
  pinMode(PINO_RELE, OUTPUT);
}

void loop() {
  digitalWrite(PINO_RELE, HIGH);
  Serial.println("HIGH");
  delay(3000);
  digitalWrite(PINO_RELE, LOW);
  Serial.println("LOW");
  delay(3000);
}
