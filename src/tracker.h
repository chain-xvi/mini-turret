#pragma once
#include <stdlib.h>

struct Tracker {
  int pan=90, tilt=90, left=0, right=0;
  int bgL=0, bgR=0, samples=0, streak=0, lost=0;
  int direction=1, probe=0, reference=0, sweep=2;
  bool manual=false, armed=false;
  static int clamp(int x,int lo,int hi){return x<lo?lo:x>hi?hi:x;}
  bool locked() const {return streak>=3 && !manual;}
  const char* state() const {
    return manual?"Manual":samples<16?"Calibrating":locked()?"Locked":lost?"Searching":"Following";
  }
  void overrideAt(int p,int t){
    manual=true;
    armed=false;
    streak=probe=0;
    pan=clamp(p,55,125);
    tilt=clamp(t,70,110);
  }
  void pair(int l,int r){
    left=l;
    right=r;
    if(manual) return;
    if(samples<16){
      if(l<15 || r<15) return;
      bgL+=l;
      bgR+=r;
      if(++samples==16){
        bgL/=16;
        bgR/=16;
        lost=1;
      }
      return;
    }
    bool a=l>=12 && l+10<bgL, b=r>=12 && r+10<bgR;
    if(!a && !b){
      streak=probe=0;
      if(++lost>=4){
        lost=4;
        if(pan>=125) sweep=-2;
        if(pan<=55) sweep=2;
        pan=clamp(pan+sweep,55,125);
        tilt+= (tilt<90)-(tilt>90);
      }
      return;
    }
    lost=0;
    int error=a && b?l-r:a?-15:15;
    if(abs(error)>4){
      pan=clamp(pan+(error>0?2:-2),55,125);
      streak=probe=0;
      return;
    }
    if(streak<3) ++streak;
    // Compare ranges before and after a small vertical step.
    int range=(l+r)/2;
    if(++probe==5){
      reference=range;
      if(tilt>=110 || tilt<=70) direction=tilt>=110?-1:1;
      tilt=clamp(tilt+2*direction,70,110);
    }else if(probe==7){
      if(range>=reference-1) direction=-direction;
      probe=0;
    }
  }
};
