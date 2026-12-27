#include <Preferences.h>
#include <Arduino.h>
#include <WiFi.h>
#include <WebServer.h>
#include "tracker.h"
#include "panel.h"

constexpr int PAN=0,TILT=1,TRIG[]={3,7},ECHO[]={4,5},UNUSED=6,RGB=8;
// External 5 V star supply for SG90s and board. Both sonars use 3V3.
// Remove external power and isolate servo leads before USB flashing.
WebServer server(80);
Tracker tracker;
uint32_t lastPing,armedAt;
int side=0,first;
char password[17];

void drive(){
  int angles[]={tracker.pan,tracker.tilt};
  for(int i=0;i<2;++i)
    ledcWrite(i,(1500+(angles[i]-90)*10)*16384/20000);
  bool show=tracker.armed && tracker.locked();
  neopixelWrite(RGB,show?25:0,tracker.locked()?12:0,show?0:10);
}
int ping(int i){
  digitalWrite(TRIG[i],HIGH);
  delayMicroseconds(12);
  digitalWrite(TRIG[i],LOW);
  return pulseIn(ECHO[i],HIGH,18000)/58;
}
void command(){
  if(server.header("X-Panel")!="1") return server.send(403);
  String op=server.arg("op");
  if(op=="auto") tracker=Tracker();
  else if(op=="off") tracker.armed=false;
  else if(op=="arm" && tracker.samples==16 && !tracker.manual){
    armedAt=millis();
    tracker.armed=true;
  }else if(op=="manual" && server.hasArg("p") && server.hasArg("t")){
    tracker.overrideAt(server.arg("p").toInt(),server.arg("t").toInt());
  }else return server.send(400);
  side=0;
  drive();
  server.send(204);
}
void setup(){
  pinMode(UNUSED,INPUT_PULLDOWN);
  Serial.begin(115200);
  for(int i=0;i<2;++i){
    pinMode(TRIG[i],OUTPUT);
    digitalWrite(TRIG[i],LOW);
    pinMode(ECHO[i],INPUT);
    ledcSetup(i,50,14);
    ledcAttachPin(i?TILT:PAN,i);
  }
  drive();
  WiFi.mode(WIFI_AP);
  Preferences prefs;
  prefs.begin("turret",false);
  if(prefs.getString("key","").length()==16){
    prefs.getString("key",password,sizeof password);
  }else{
  snprintf(password,sizeof password,"%08lx%08lx",(unsigned long)esp_random(),(unsigned long)esp_random());
    prefs.putString("key",password);
  }
  prefs.end();
  WiFi.softAP("Mini-Turret",password,1,0,1);
  const char* headers[]={"X-Panel"};
  server.collectHeaders(headers,1);
  server.on("/",HTTP_GET,[]{server.send_P(200,"text/html",panel);});
  server.on("/cmd",HTTP_POST,command);
  server.on("/data",HTTP_GET,[]{
    char data[160];
    snprintf(data,sizeof data,"[%d,%d,%d,%d,\"%s\",%d,%d]",tracker.left,tracker.right,
      tracker.pan,tracker.tilt,tracker.state(),tracker.armed,tracker.samples);
    server.sendHeader("Cache-Control","no-store");
    server.send(200,"application/json",data);
  });
  server.begin();
  lastPing=millis();
}
void loop(){
  server.handleClient();
  uint32_t now=millis();
  static uint32_t printed=0;
  if(now-printed>3000 && Serial){
    Serial.printf("Mini-Turret password %s\n",password);
    printed=now;
  }
  if(tracker.armed && (now-armedAt>=30000 || !WiFi.softAPgetStationNum())){
    tracker.armed=false;
    drive();
  }
  if(now-lastPing<65) return;
  if(now-lastPing>250){
    tracker.armed=false;
    tracker.streak=0;
    side=0;
    drive();
  }
  lastPing=now;
  if(!side) first=ping(0);
  else {
    tracker.pair(first,ping(1));
    drive();
  }
  side^=1;
}
