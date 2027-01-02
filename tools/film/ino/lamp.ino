int sensor = A0;
int lamp = 9;

void setup() {
  pinMode(lamp, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int dark = analogRead(sensor);
  Serial.println(dark);

  if (dark > 600) {
    digitalWrite(lamp, HIGH);
  } else {
    digitalWrite(lamp, LOW);
  }
  delay(200);
}
