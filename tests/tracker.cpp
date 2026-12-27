#include "../src/tracker.h"
#include <cassert>
int main(){
  Tracker t;
  t.pair(0,110);
  assert(!t.samples);
  for(int i=0;i<16;++i) t.pair(110,120);
  assert(t.bgL==110 && t.bgR==120 && !t.locked());
  t.pair(40,70);
  assert(t.pan<90);
  t.pair(80,40);
  assert(t.pan==90);
  t.pair(40,41);
  t.pair(40,41);
  assert(!t.locked());
  t.pair(41,40);
  assert(t.locked());
  t.pair(41,40);
  t.pair(41,40);
  assert(t.tilt==92);
  t.pair(0,0);
  assert(!t.locked());
  for(int i=0;i<1000;++i){
    t.pair(0,0);
    assert(t.pan>=55 && t.pan<=125);
  }
  t.armed=true;
  t.overrideAt(250,-10);
  t.pair(40,80);
  assert(t.manual && !t.armed && !t.locked() && t.pan==125 && t.tilt==70);
}
