// Todos los sonidos se calculan acá: nada grabado ni descargado
let C,M,rev,cre,creF,loops={},B={};const SR=22050;
const rn=()=>Math.random()*2-1;
function buf(d,f){const n=d*SR|0,b=C.createBuffer(1,n,SR),a=b.getChannelData(0);f(a,n);let m=0;for(let i=0;i<n;i++)m=Math.max(m,Math.abs(a[i]));if(m)for(let i=0;i<n;i++)a[i]/=m;return b}
function bp(a,f,q,type=0){const w=2*Math.PI*Math.min(f,SR*.45)/SR,al=Math.sin(w)/(2*q),c=Math.cos(w);let b0,b1,b2;if(type==0){b0=al;b1=0;b2=-al}else if(type==1){b0=(1-c)/2;b1=1-c;b2=b0}else{b0=(1+c)/2;b1=-1-c;b2=b0}const a0=1+al,a1=-2*c,a2=1-al;let x1=0,x2=0,y1=0,y2=0;const o=new Float32Array(a.length);for(let i=0;i<a.length;i++){const x=a[i],y=(b0*x+b1*x1+b2*x2-a1*y1-a2*y2)/a0;x2=x1;x1=x;y2=y1;y1=y;o[i]=y}return o}
const noise=n=>{const a=new Float32Array(n);for(let i=0;i<n;i++)a[i]=rn();return a};
const mix=(a,b,g=1,o=0)=>{for(let i=0;i<b.length&&i+o<a.length;i++)a[i+o]+=b[i]*g};
const env=(a,f)=>{for(let i=0;i<a.length;i++)a[i]*=f(i/SR);return a};
const modes=(a,o,fs,g,dc)=>{for(const f of fs){const d=dc*(.6+Math.random()*.8),p=Math.random()*6;for(let i=o;i<a.length&&i-o<d*6*SR;i++){const t=(i-o)/SR;a[i]+=g*Math.exp(-t/d)*Math.sin(2*Math.PI*f*t+p)}}};
const loopify=(a,x)=>{const n=a.length,k=x*SR|0;for(let i=0;i<k;i++){const t=i/k;a[i]=a[i]*Math.sqrt(t)+a[n-k+i]*Math.sqrt(1-t)}return a.slice(0,n-k)};
const lbuf=(d,f)=>{const n=(d+1)*SR|0;const a=new Float32Array(n);f(a,n);const l=loopify(a,1);const b=C.createBuffer(1,l.length,SR),c=b.getChannelData(0);let m=0;for(const v of l)m=Math.max(m,Math.abs(v));for(let i=0;i<l.length;i++)c[i]=l[i]/m;return b};
function bake(){
  const step=(lo,k)=>buf(.4,(a,n)=>{mix(a,env(bp(noise(n),lo,.9),t=>Math.exp(-t*38)),3);mix(a,env(bp(noise(n),lo*4,1.2),t=>Math.exp(-t*70)),.6);modes(a,0,[lo*.7,lo*1.3],.25,.035);if(k)creakInto(a,.05*SR|0,.25,260+Math.random()*160,.16)});
  function creakInto(a,o,d,f,g){const n=d*SR|0,e=new Float32Array(n);let i=0;while(i<n){e[i]=.6+Math.random()*.4;const t=i/n;i+=SR/(26+70*Math.sin(Math.PI*t)+Math.random()*22)|0}let s=new Float32Array(n);for(const[k,q]of[[1,14],[2.33,18],[3.9,16],[6.1,14]])mix(s,bp(e,f*k,q),1/Math.sqrt(k));env(s,t=>Math.sin(Math.PI*Math.min(1,t/d))**.6);mix(a,s,g*5,o)}
  for(let i=0;i<4;i++){B['step'+i]=step(95+i*14,i%2);B['cstep'+i]=buf(.5,(a,n)=>{mix(a,env(bp(noise(n),62+i*6,.8),t=>Math.exp(-t*17)),3);mix(a,env(bp(noise(n),700,.6),t=>Math.exp(-((t-.05)**2)*900)),.25);creakInto(a,.04*SR|0,.35,190+i*30,.14)})}
  for(let i=0;i<3;i++)B['creak'+i]=buf(1.1,a=>creakInto(a,0,1,300+i*90,1));
  B.shut=buf(.7,(a,n)=>{mix(a,env(bp(noise(n),110,.8),t=>Math.exp(-t*14)),3);modes(a,0,[82,143,231,390],.3,.06);mix(a,env(bp(noise(n),2200,2),t=>Math.exp(-((t-.07)**2)*9000)),.5)});
  B.drawer=buf(.75,(a,n)=>{mix(a,env(bp(noise(n),900,.8),t=>t<.5?.4+.6*Math.sin(t*50)**2:Math.exp(-(t-.5)*30)),.8);mix(a,bp(env(noise(n),t=>t>.5?Math.exp(-(t-.5)*30):0),240,1),4)});
  B.keys=buf(1,a=>{for(let k=0;k<9;k++)modes(a,(Math.random()*.4*SR)|0,[2900+Math.random()*3500,4100+Math.random()*3000],.3,.05)});
  B.item=buf(.35,(a,n)=>{mix(a,env(bp(noise(n),1800,.7),t=>Math.sin(Math.min(1,t/.3)*Math.PI)**2),1);modes(a,SR*.1|0,[520,910],.1,.04)});
  B.paper=buf(.6,(a,n)=>{const s=noise(n);let g=0;for(let i=0;i<n;i++){if(Math.random()<.004)g=Math.random();s[i]*=g;g*=.997}mix(a,bp(s,3600,.7),1)});
  B.glass=buf(1.4,(a,n)=>{mix(a,env(bp(noise(n),4200,.5),t=>Math.exp(-t*22)),2);for(let k=0;k<34;k++)modes(a,(Math.random()**2*.7*SR)|0,[2200+Math.random()*6500],.35*Math.random(),.05)});
  B.clicks=buf(1.5,a=>{let t=.02,g=.15;while(t<1.35){const o=t*SR|0,e=env(bp(noise(700),1500+Math.random()*500,3),t=>Math.exp(-t*260));mix(a,e,1.2,o);modes(a,o,[980,2300],.12,.006);t+=g*(.8+Math.random()*.3);g=Math.max(.028,g*.86);if(g<.03&&Math.random()<.06)g=.17}});
  const voice=(d,f0,form,nz)=>(a,n)=>{let p=0;const s=new Float32Array(n);for(let i=0;i<n;i++){const t=i/n;p+=f0(t)*(1+.05*rn())/SR;s[i]=((p%1)*2-1)*(1-nz)+rn()*nz}for(const[f,q,g]of form)mix(a,bp(s,f,q),g);};
  for(let i=0;i<3;i++)B['rasp'+i]=buf(1.9,(a,n)=>{voice(1.9,t=>46+12*Math.sin(t*7+i),[[420+i*70,3,1],[1100+i*130,5,.7],[2600,4,.4]],.55)(a,n);env(a,t=>Math.sin(Math.PI*Math.min(1,t/1.9))**1.5*(.6+.4*Math.sin(t*(40+i*9))))});
  B.alert=buf(1.3,(a,n)=>{voice(1.3,t=>180+260*Math.sin(Math.PI*t)+40*Math.sin(t*90),[[800,2.5,1],[1900,4,1],[3300,5,.6]],.4)(a,n);env(a,t=>Math.min(1,t*14)*Math.max(0,1-t/1.3));for(let i=0;i<n;i++)a[i]=Math.tanh(a[i]*4)});
  B.scream=buf(1.9,(a,n)=>{for(const k of[1,1.06,1.49])voice(1.9,t=>(520+420*Math.sin(Math.PI*Math.min(1,t*1.6))+130*Math.sin(t*160))*k,[[1100,1.5,1],[2500,2.5,1.2],[4100,3,.9]],.42)(a,n);env(a,t=>Math.min(1,t*60)*Math.min(1,(1.9-t)*2.2));for(let i=0;i<n;i++)a[i]=Math.tanh(a[i]*5)+.35*Math.tanh(6*Math.sin(i/SR*2*Math.PI*47))*Math.exp(-i/SR*2)});
  B.heart=buf(.6,a=>{for(const[o,g]of[[0,1],[.17,.7]])for(let i=o*SR|0;i<a.length;i++){const t=i/SR-o;a[i]+=g*Math.exp(-t*20)*Math.sin(2*Math.PI*(52-40*t)*t)}});
  B.gasp=buf(.9,(a,n)=>{mix(a,env(bp(noise(n),1500,1.1),t=>Math.min(1,t*9)*Math.exp(-Math.max(0,t-.25)*7)),1);mix(a,env(bp(noise(n),650,2),t=>Math.min(1,t*6)*Math.exp(-Math.max(0,t-.2)*8)),.7)});
  B.breath=lbuf(3,(a,n)=>{const s=noise(n),i=bp(s,1500,1),e=bp(s,700,1.1);for(let k=0;k<n;k++){const t=(k/SR)%1.5;a[k]=i[k]*(t<.6?Math.sin(t/.6*Math.PI)**2:0)+e[k]*1.3*(t>.7?Math.sin((t-.7)/.8*Math.PI)**2:0)}});
  B.thunder=buf(5,(a,n)=>{mix(a,env(bp(noise(n),85,.5),t=>Math.min(1,t*5)*Math.exp(-t*.9)*(.6+.4*Math.sin(t*9+Math.sin(t*5)*2))),2);mix(a,env(bp(noise(n),420,.5),t=>Math.exp(-t*3.2)*Math.min(1,t*12)),.4)});
  B.tick=buf(.12,a=>{modes(a,0,[1450,2700],.4,.01);modes(a,400,[480],.15,.02)});
  B.chime=buf(4,a=>modes(a,0,[262,524,786,1100,1660],.3,1));
  B.unlock=buf(.8,(a,n)=>{for(const t of[0,.14,.42]){mix(a,env(bp(noise(n>>2),t>.4?300:1700,1.5),t=>Math.exp(-t*60)),2,t*SR|0);modes(a,t*SR|0,[700,1900,3100],.2,.02)}});
  B.sting=buf(2.6,(a,n)=>{for(const f of[92,97.5,131,185,196,277,294]){let p=Math.random();for(let i=0;i<n;i++){const t=i/SR;p+=f*(1+.008*Math.sin(t*34))/SR;a[i]+=((p%1)*2-1)*Math.min(1,t*25)*Math.exp(-t*1.4)}}a.set(bp(a,1500,.6,1))});
  B.good=buf(2.4,a=>{[392,466,587].forEach((f,i)=>modes(a,i*.16*SR|0,[f,f*2.01,f*3],.2,.45))});
  B.piano=buf(3,a=>{for(const f of[65.4,69.3,98,103.8,138.6])for(const h of[1,2,3,4,5])modes(a,(Math.random()*300)|0,[f*h*(1+h*h*.0004)],.4/h,.7)});
  B.thudFar=buf(1.2,(a,n)=>{mix(a,env(bp(noise(n),70,.9),t=>Math.exp(-t*8)),2)});
  for(let i=0;i<3;i++)B['susurro'+i]=buf(2.6,(a,n)=>{const s=noise(n);let t=.1;while(t<2.2){const d=.07+Math.random()*.16,o=t*SR|0,f=700+Math.random()*2600,seg=new Float32Array(d*SR|0);for(let k=0;k<seg.length;k++)seg[k]=s[o+k]*Math.sin(Math.PI*k/seg.length);mix(a,bp(seg,f,3.5),1.4,o);mix(a,bp(seg,f*1.8+900,4),.8,o);if(Math.random()<.4)mix(a,env(bp(noise(900),5200,2),t=>Math.exp(-t*90)),.5,o);t+=d*(.8+Math.random()*.7);if(Math.random()<.2)t+=.22}});
  B.golpes=buf(1.9,(a,n)=>{for(const[t,g]of[[0,.7],[.42,.85],[.8,1]]){mix(a,env(bp(noise(SR*.5|0),150,1.2),t=>Math.exp(-t*24)),3*g,t*SR|0);modes(a,t*SR|0,[118,205,340],.35*g,.05)}});
  B.arriba=buf(4.2,(a,n)=>{for(let k=0;k<7;k++){const o=(k*.56+Math.random()*.05)*SR|0;mix(a,env(bp(noise(SR*.5|0),68,1),t=>Math.exp(-t*13)),3,o);creakInto(a,o+1800,.3,170+Math.random()*120,.1)}a.set(bp(a,420,.7,1))});
  for(let i=0;i<2;i++)B['madera'+i]=buf(.6,(a,n)=>{for(const t of[0,.07+i*.05,.19]){mix(a,env(bp(noise(SR*.2|0),900+i*300,2.5),t=>Math.exp(-t*75)),1.6,t*SR|0);modes(a,t*SR|0,[520+i*90,1130,1840],.3,.016)}creakInto(a,.1*SR|0,.35,520,.16)});
  B.grieta=buf(1,(a,n)=>{for(let k=0;k<14;k++){const o=Math.random()**2*.7*SR|0;mix(a,env(bp(noise(1200),3000+Math.random()*3500,2),t=>Math.exp(-t*190)),1,o);modes(a,o,[2600+Math.random()*2500],.3,.012)}});
  B.tiro=buf(1.6,(a,n)=>{mix(a,env(noise(n),t=>Math.exp(-t*55)),3);mix(a,env(bp(noise(n),140,.6),t=>Math.exp(-t*11)),6);mix(a,env(bp(noise(n),900,.5),t=>Math.exp(-t*16)),2);for(let i=0;i<n;i++){const t=i/SR;a[i]=Math.tanh(a[i]*2.2+3*Math.exp(-t*24)*Math.sin(2*Math.PI*(95-50*t)*t))}});
  B.tronco=buf(.9,(a,n)=>{mix(a,env(bp(noise(n),190,.8),t=>Math.exp(-t*20)),5);modes(a,0,[142,236,418,690],.5,.05);mix(a,env(bp(noise(n),2100,.7),t=>Math.exp(-t*45)),1.4);for(let k=0;k<12;k++){const o=(.02+Math.random()**1.6*.4)*SR|0;mix(a,env(bp(noise(900),900+Math.random()*2400,2),t=>Math.exp(-t*160)),1.5*Math.random(),o)}});
  B.gota=buf(.5,a=>{let p=0;for(let i=0;i<a.length;i++){const t=i/SR;p+=(820+900*Math.min(1,t*26))/SR;a[i]=Math.sin(6.283*p)*Math.exp(-t*26)}});
  B.lejos=buf(3.4,(a,n)=>{voice(3.4,t=>300+190*Math.sin(Math.min(1,t/2.4)*Math.PI)+16*Math.sin(t*34),[[700,2,1],[1500,4,.7]],.3)(a,n);env(a,t=>Math.min(1,t*2.2)*Math.max(0,1-t/3.4)**1.2);a.set(bp(a,900,.7,1))});
  // melodía propia de caja de música, un poco desafinada
  {const mel=[[0,69],[.5,72],[1,76],[1.5,75],[2,76],[3,72],[4,68],[4.5,71],[5,74],[5.5,72],[6,71],[8,69],[8.5,72],[9,77],[9.5,76],[10,74],[11,71],[12,68],[12.75,64],[13.5,69]],bass=[[0,45],[2,52],[4,44],[6,52],[8,41],[10,50],[12,40],[13.5,45]],T=.46;B.caja=buf(17*T+3,a=>{for(const[t,m]of mel.concat(bass)){const f=440*2**((m-69)/12)*(1+(Math.random()-.5)*.012),o=(t*T*(1+t*.012)+Math.random()*.015)*SR|0,g=m<60?.22:.3;modes(a,o,[f],g,.55);modes(a,o,[f*2.005,f*4.02],g*.3,.2);modes(a,o,[f*6.3],g*.12,.03)}})}
  B.rain=lbuf(5,(a,n)=>{mix(a,bp(noise(n),1100,.4),.6);mix(a,bp(noise(n),300,.5),.6);for(let i=0;i<500;i++)modes(a,Math.random()*n|0,[900+Math.random()*2600],.1*Math.random(),.004)});
  B.wind=lbuf(8,(a,n)=>{const s=noise(n),l=bp(s,260,2.2),h=bp(s,640,5);for(let i=0;i<n;i++){const t=i/SR*2*Math.PI/8;a[i]=l[i]*(.6+.4*Math.sin(t*2)+.25*Math.sin(t*5+1))+h[i]*1.2*Math.max(0,Math.sin(t*3+2))**2}});
  B.drone=lbuf(9,(a,n)=>{for(const[f,g]of[[41,1],[41.4,1],[61.7,.5],[87.3,.3],[92.5,.18]])for(let i=0;i<n;i++){const t=i/SR;a[i]+=g*Math.sin(2*Math.PI*f*t+Math.sin(t*.7+f)*1.5)*(.7+.3*Math.sin(t*.5+f))}const w=bp(noise(n),230,5);for(let i=0;i<n;i++)a[i]+=w[i]*1.6*(.5+.5*Math.sin(i/SR*.7))});
  B.chase=lbuf(4,(a,n)=>{const T=SR*.25|0;for(let k=0;k*T<n;k++){const ac=k%4==0?1:.5;for(const f of k%16<8?[73.4,77.8,110]:[69.3,73.4,103.8]){let p=0;for(let i=0;i<T&&k*T+i<n;i++){const t=i/SR;p+=f/SR;a[k*T+i]+=((p%1)*2-1)*Math.exp(-t*9)*ac}}if(k%2==0)for(let i=0;i<T&&k*T+i<n;i++){const t=i/SR;a[k*T+i]+=3*Math.exp(-t*15)*Math.sin(2*Math.PI*(62-90*t)*t)}}const h=new Float32Array(n);for(const f of[622,659,698]){let p=0;for(let i=0;i<n;i++){p+=f*(1+.012*Math.sin(i/SR*41+f))/SR;h[i]+=(p%1)*2-1}}mix(a,bp(h,1300,1),.28);a.set(bp(a,2400,.7,1))});
}
export const A={ready:false,get off(){return !C||C.state!='running'},
  start(){if(C){C.resume();return}const K=window.AudioContext||window.webkitAudioContext;if(!K)return;C=new K();C.resume();try{if(navigator.audioSession)navigator.audioSession.type='playback'}catch{}
    M=C.createDynamicsCompressor();M.threshold.value=-14;M.ratio.value=5;this.vol=C.createGain();M.connect(this.vol).connect(C.destination);
    bake();rev=C.createConvolver();const IR=C.sampleRate,n=IR*1.6|0,ir=C.createBuffer(2,n,IR);for(let c=0;c<2;c++){const d=ir.getChannelData(c);let l=0;for(let i=0;i<n;i++){l+=(rn()-l)*.2;d[i]=l*Math.exp(-i/IR*4.2)}}rev.buffer=ir;const rg=C.createGain();rg.gain.value=.32;rev.connect(rg).connect(M);
    cre=this.pan(1.1);creF=C.createBiquadFilter();creF.type='lowpass';creF.frequency.value=8000;creF.connect(cre);
    for(const[k,v]of[['rain',.05],['wind',.04],['drone',.2],['chase',0],['breath',0]]){const s=C.createBufferSource(),g=C.createGain();s.buffer=B[k];s.loop=true;g.gain.value=v;s.connect(g).connect(M);s.start();loops[k]=g}this.ready=true},
  pan(ref=1){const p=C.createPanner();p.panningModel='HRTF';p.distanceModel='inverse';p.refDistance=ref;p.rolloffFactor=1.15;p.connect(M);p.connect(rev);return p},
  set(p,x,y,z){if(p.positionX){p.positionX.value=x;p.positionY.value=y;p.positionZ.value=z}else p.setPosition(x,y,z)},
  ear(x,y,z,fx,fz){if(!C)return;const l=C.listener;if(l.positionX){l.positionX.value=x;l.positionY.value=y;l.positionZ.value=z;l.forwardX.value=fx;l.forwardY.value=0;l.forwardZ.value=fz;l.upX.value=0;l.upY.value=1;l.upZ.value=0}else{l.setPosition(x,y,z);l.setOrientation(fx,0,fz,0,1,0)}},
  creature(x,y,z,open){if(!C)return;this.set(cre,x,y,z);creF.frequency.setTargetAtTime(open?9000:950,C.currentTime,.12)},
  play(n,v=1,o={}){if(!C||!B[n])return;const s=C.createBufferSource(),g=C.createGain();s.buffer=B[n];s.playbackRate.value=(o.rate||1)*(1+rn()*(o.vary??.05));g.gain.value=v;s.connect(g);if(o.cre)g.connect(creF);else if(o.at){const p=this.pan(o.ref||1.3);this.set(p,o.at.x,o.at.y??1,o.at.z);g.connect(p);s.onended=()=>p.disconnect()}else{g.connect(M);if(o.wet)g.connect(rev)}s.start();if(o.id)(this.one||={})[o.id]=s},
  loop(n,v,t=.4){if(C&&loops[n])loops[n].gain.setTargetAtTime(v,C.currentTime,t)},
  stop(k){try{this.one?.[k]?.stop()}catch{}},suspend(){C&&C.suspend()},resume(){C&&C.resume()}};
