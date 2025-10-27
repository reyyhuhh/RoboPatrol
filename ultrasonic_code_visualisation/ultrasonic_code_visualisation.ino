#define NUM_SENSORS 4 // number of HC-SR04 sensors

const int trigPins[NUM_SENSORS] = {2, 4, 6, 8}; //Trigger pins
const int echoPins[NUM_SENSORS] = {3, 5, 7, 9}; //Echo pins

void setup(){
  Serial.begin(9600);
  for (int i = 0; i < NUM_SENSORS; i++){
    pinMode(trigPins[i], OUTPUT);
    pinMode(echoPins[i], INPUT);
  }
}

void loop(){
  for (int i= 0; i < NUM_SENSORS; i++){
    float distance = measureDistance(trigPins[i], echoPins[i]);
    Serial.print(distance);
    if (i < NUM_SENSORS -1) Serial.print(","); //Seperate values by commas
  }
  Serial.println();
  delay(500);
}

float measureDistance(int trigPin, int echoPin){
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  long duration = pulseIn(echoPin, HIGH);
  float distance = (duration * 0.0343) / 2;
  return distance;
}