// Driver Drowsiness Detection System - Part 2 (IoT Based)
// Author: Avishkar Choure
// ESP8266 (NodeMCU) Code for Hardware Alert System

#include <ESP8266WiFi.h>

const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";

WiFiServer server(80);

int buzzer = D1;
int led = D2;

void setup() {
  Serial.begin(9600);

  pinMode(buzzer, OUTPUT);
  pinMode(led, OUTPUT);

  digitalWrite(buzzer, LOW);
  digitalWrite(led, LOW);

  WiFi.begin(ssid, password);
  Serial.print("Connecting");

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\nConnected!");
  Serial.print("IP Address: ");
  Serial.println(WiFi.localIP());

  server.begin();
}

void loop() {
  WiFiClient client = server.available();
  if (!client) return;

  String request = client.readStringUntil('\r');
  Serial.println(request);
  client.flush();

  if (request.indexOf("/alert") != -1) {
    digitalWrite(buzzer, HIGH);
    digitalWrite(led, HIGH);
    delay(3000);
    digitalWrite(buzzer, LOW);
    digitalWrite(led, LOW);
  }

  client.println("HTTP/1.1 200 OK");
  client.println("Content-Type: text/html\n");
  client.println("OK");
}

