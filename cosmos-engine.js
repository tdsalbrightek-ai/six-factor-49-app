/* SIX FACTOR 49 – COSMOS ENGINE
 * Research-only transfer of numerical methods: spectral analysis, graph diagnostics,
 * scalar Kalman filtering and Monte-Carlo permutation null model.
 * No physical interactions, prediction, or claim of improved lottery odds.
 */
(function(){
'use strict';
const $=s=>document.querySelector(s);
const fmt=n=>Number(n).toLocaleString('de-DE',{maximumFractionDigits:4});
function dftPower(x){
 const n=x.length;if(n<8)return [];
 let size=1;while(size<n)size<<=1;
 const re=new Float64Array(size),im=new Float64Array(size);
 for(let i=0;i<n;i++)re[i]=x[i];
 for(let i=1,j=0;i<size;i++){
  let bit=size>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;
  if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}
 }
 for(let len=2;len<=size;len<<=1){
  const angle=-2*Math.PI/len,wlenR=Math.cos(angle),wlenI=Math.sin(angle);
  for(let i=0;i<size;i+=len){
   let wr=1,wi=0,half=len>>1;
   for(let j=0;j<half;j++){
    const uR=re[i+j],uI=im[i+j],vR=re[i+j+half]*wr-im[i+j+half]*wi,vI=re[i+j+half]*wr+im[i+j+half]*wi;
    re[i+j]=uR+vR;im[i+j]=uI+vI;re[i+j+half]=uR-vR;im[i+j+half]=uI-vI;
    const next=wr*wlenR-wi*wlenI;wi=wr*wlenI+wi*wlenR;wr=next;
   }
  }
 }
 const out=[];for(let k=1;k<=Math.floor(size/2);k++)out.push({k,period:n/k,power:(re[k]*re[k]+im[k]*im[k])/n});
 return out.sort((a,b)=>b.power-a.power);
}
function kalmanRate(events){
 let mean=6/49, variance=.02, q=.0008, r=.12;
 for(const hit of events){variance+=q;const gain=variance/(variance+r);mean+=gain*(hit-mean);variance=(1-gain)*variance;}
 return {rate:mean,uncertainty:Math.sqrt(variance)};
}
function graphStats(draws){
 const edge=Array.from({length:50},()=>Array(50).fill(0)),degree=Array(50).fill(0);
 for(const d of draws){const a=[...d.numbers].sort((x,y)=>x-y);for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){edge[a[i]][a[j]]++;edge[a[j]][a[i]]++;}}
 for(let i=1;i<=49;i++)for(let j=1;j<=49;j++)degree[i]+=edge[i][j];
 const edges=[];for(let i=1;i<=49;i++)for(let j=i+1;j<=49;j++)if(edge[i][j])edges.push({a:i,b:j,w:edge[i][j]});
 return {degree,edges:edges.sort((a,b)=>b.w-a.w).slice(0,10)};
}
function seeded(seed){let x=seed>>>0;return()=>{x^=x<<13;x^=x>>>17;x^=x<<5;return(x>>>0)/4294967296;};}
function lagOne(events){
 const mean=events.reduce((a,b)=>a+b,0)/events.length;let num=0,den=0;
 for(let i=0;i<events.length;i++){const d=events[i]-mean;den+=d*d;if(i)num+=(events[i]-mean)*(events[i-1]-mean);}
 return den?num/den:0;
}
function monteCarlo(events,iterations,seed){
 const rng=seeded(seed),sample=[...events],observed=Math.abs(lagOne(events));let extreme=0;
 for(let r=0;r<iterations;r++){
  for(let i=sample.length-1;i>0;i--){const j=Math.floor(rng()*(i+1));[sample[i],sample[j]]=[sample[j],sample[i]];}
  if(Math.abs(lagOne(sample))>=observed)extreme++;
 }
 return {p:(extreme+1)/(iterations+1),observed};
}
function run(){
 const status=$('#cosmosStatus'),out=$('#cosmosResult'),btn=$('#runCosmos');
 if(!Array.isArray(window.history) && typeof history==='undefined'){status.textContent='Historische Daten sind nicht erreichbar.';return;}
 const data=typeof history!=='undefined'?history:window.history;
 if(!Array.isArray(data)||data.length<100){status.textContent='Bitte warten: Die historische Datenbank ist noch nicht vollständig geladen.';return;}
 btn.disabled=true;status.textContent='Berechne Spektren, Netzwerk, Kalman-Schätzungen und Monte-Carlo-Referenz …';
 try{
  const freq=Array(50).fill(0);data.forEach(d=>d.numbers.forEach(n=>freq[n]++));
  const graph=graphStats(data),series=[];
  for(let n=1;n<=49;n++)series.push({n,events:data.map(d=>d.numbers.includes(n)?1:0)});
  const spectral=series.map(s=>({n:s.n,peak:dftPower(s.events).slice(0,1)[0]||null}));
  const peaks=spectral.filter(x=>x.peak).sort((a,b)=>b.peak.power-a.peak.power).slice(0,5);
  const kalman=series.map(s=>({n:s.n,...kalmanRate(s.events)})).sort((a,b)=>b.rate-a.rate);
  const events=data.map(d=>d.numbers.includes(1)?1:0),observed=events.reduce((a,b)=>a+b,0);
  const p=monteCarlo(events,observed,5000,490049);
  const topFreq=Array.from({length:49},(_,i)=>i+1).sort((a,b)=>freq[b]-freq[a]||a-b).slice(0,10);
  const topGraph=graph.edges.slice(0,5).map(e=>e.a+'–'+e.b+' ('+e.w+'×)').join(', ');
  out.innerHTML='<div class="result"><b>Datengrundlage</b><p>'+data.length.toLocaleString('de-DE')+' Ziehungen · '+data[0].date+' bis '+data[data.length-1].date+'</p><div class="tip"><span>Häufigste Zahlen (rein historisch)</span><b>'+topFreq.join(', ')+'</b></div><div class="tip"><span>Stärkste Zahlenpaare im Netzwerk</span><b>'+topGraph+'</b></div><div class="tip"><span>Stärkste DFT-Spektralpeaks</span><b>'+peaks.map(x=>x.n+': Periode '+fmt(x.peak.period)).join(' · ')+'</b></div><div class="tip"><span>Kalman-Schätzer – höchste geglättete Raten</span><b>'+kalman.slice(0,5).map(x=>x.n+' ('+fmt(x.rate*100)+' %)').join(' · ')+'</b></div><div class="tip"><span>Monte-Carlo-Nullmodell für Zahl 1</span><b>p≈'+fmt(p)+'</b></div><p class="small">Interpretation: Das Netzwerk zählt gemeinsame Vorkommen, die DFT sucht periodische Komponenten und der Kalman-Filter glättet eine zeitabhängige Trefferquote. Der Monte-Carlo-Wert ist ein Permutationstest auf serielle Abhängigkeit (Lag-1-Autokorrelation) der Zahl 1, kein Nachweis eines Musters. Bei 49 Zahlen und vielen getesteten Frequenzen wären Mehrfachtests und unabhängige Validierung zwingend.</p><p class="small">Wichtig: Diese erste COSMOS-Version ist ein Diagnose-Labor, noch keine freigegebene Tippstrategie. Die Methoden dürfen erst nach vorab festgelegter Walk-forward-Prüfung mit V17 und Zufallsportfolios bewertet werden.</p></div>';
  status.textContent='COSMOS-Analyse abgeschlossen. Keine Daten oder V17-Tippfelder wurden verändert.';
 }catch(e){status.textContent='COSMOS-Analyse fehlgeschlagen: '+e.message;}
 finally{btn.disabled=false;}
}
document.addEventListener('DOMContentLoaded',()=>{const b=$('#runCosmos');if(b)b.addEventListener('click',run);});
})();
