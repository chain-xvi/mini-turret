#pragma once
const char panel[] PROGMEM=R"HTML(<!doctype html>
<meta name=viewport content="width=device-width,initial-scale=1"><title>Mini Turret</title>
<style>body{background:#142724;color:ivory;font:18px system-ui;max-width:420px;margin:6vh auto;padding:18px}button,input{padding:14px;margin:6px 0;width:100%;border:none;border-radius:8px;accent-color:coral}button{background:#c9f693;font:bold 16px system-ui}pre{color:#c9f693;line-height:2}</style>
<h1>Mini Turret</h1><pre id="statusBox">Connecting...</pre>
<button onclick="send('auto')">Recalibrate and follow</button>
<button onclick="send('arm')">Enable RGB lock signal for 30 s</button>
<button onclick="send('off')">Disable signal</button>
<p>Manual pan <output id=x>90</output>&deg;<input id=p type=range min=55 max=125 value=90 oninput="x.value=value">
Tilt <output id=y>90</output>&deg;<input id=t type=range min=70 max=110 value=90 oninput="y.value=value">
<button onclick="send('manual')">Hold manual position</button><div id=msg></div>
<script>
async function send(op){
 try{let r=await fetch('/cmd?op='+op+'&p='+p.value+'&t='+t.value,{method:'POST',headers:{'X-Panel':'1'}})
 msg.textContent=r.ok?'':'Complete automatic calibration first.'}catch{msg.textContent='Connection lost'}
}
async function poll(){
 try{let [a,b,c,d,s,e,f]=await (await fetch('/data')).json()
 statusBox.textContent=s+' · '+f+'/16 · '+(e?'Armed':'Off')+'\nLeft '+(a||'-')+' cm   Right '+(b||'-')+' cm\nPan '+c+'°   Tilt '+d+'°'}
 catch{statusBox.textContent='Offline'}
 setTimeout(poll,350)
}
poll()
</script>)HTML";
