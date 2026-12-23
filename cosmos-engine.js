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

function buildCosmosPortfolio(train){
 const freq=Array(50).fill(0),edge=Array.from({length:50},()=>Array(50).fill(0));
 for(const d of train){
  const nums=d.numbers;
  for(const n of nums)freq[n]++;
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){edge[nums[i]][nums[j]]++;edge[nums[j]][nums[i]]++;}
 }
 const metrics=[];
 for(let n=1;n<=49;n++){
  const events=train.map(d=>d.numbers.includes(n)?1:0);
  const k=kalmanRate(events).rate;
  const deg=edge[n].reduce((a,b)=>a+b,0);
  const recent=events.slice(-256),recentMean=recent.reduce((a,b)=>a+b,0)/recent.length;
  const centered=recent.map(v=>v-recentMean);
  const peak=dftPower(centered).slice(0,1)[0]?.power||0;
  metrics.push({n,f:freq[n]/(train.length*6),k,g:deg/(train.length*15),s:Math.log1p(peak)});
 }
 const z=key=>{const m=metrics.reduce((a,x)=>a+x[key],0)/49,sd=Math.sqrt(metrics.reduce((a,x)=>a+(x[key]-m)**2,0)/49)||1;return x=>(x[key]-m)/sd;};
 const score=metrics.map(x=>({n:x.n,v:.35*z('f')(x)+.30*z('g')(x)+.25*z('k')(x)+.10*z('s')(x)})).sort((a,b)=>b.v-a.v||a.n-b.n);
 const order=score.map(x=>x.n),out=[];
 for(let start=0;start<48;start++)out.push({numbers:Array.from({length:6},(_,k)=>order[(start+k)%49]).sort((a,b)=>a-b)});
 return out;
}
function runCosmosWalkForward(){
 const button=$('#runCosmosWalk'),status=$('#cosmosWalkStatus'),out=$('#cosmosWalkResult');
 if(!button||!Array.isArray(history)||history.length!==5074||!Array.isArray(T)||T.length!==48){status.textContent='Benötigt werden 5.074 Ziehungen und 48 V17-Felder.';return;}
 button.disabled=true;status.textContent='COSMOS wird in chronologischen Trainings- und Testfenstern geprüft …';
 try{
  const folds=[],startSize=1000,testSize=100,total=history.length;
  for(let start=startSize;start<total;start+=testSize){
   const train=history.slice(0,start),test=history.slice(start,Math.min(start+testSize,total));
   const cosmic=scorePortfolioOn(buildCosmosPortfolio(train),test),v17=scorePortfolioOn(T,test);
   const rng=seededRandom(490490+start),random=[];
   for(let i=0;i<10;i++)random.push(scorePortfolioOn(createRandomPortfolio(rng),test));
   const mean=k=>random.reduce((a,x)=>a+x[k],0)/random.length;
   folds.push({from:test[0].date,to:test[test.length-1].date,n:test.length,c:cosmic,v:v17,r:{avg:mean('avg'),ge3:mean('ge3'),ge4:mean('ge4'),ge5:mean('ge5'),eq6:mean('eq6')}});
  }
  const n=folds.reduce((a,f)=>a+f.n,0),avg=k=>folds.reduce((a,f)=>a+f[k].avg*f.n,0)/n,sum=(k,m)=>folds.reduce((a,f)=>a+f[k][m],0);
  const randAvg=folds.reduce((a,f)=>a+f.r.avg*f.n,0)/n,rand=(m)=>folds.reduce((a,f)=>a+f.r[m],0);
  const fnum=x=>fmt(x),fn=x=>Math.round(x).toLocaleString('de-DE');
  const rows=[['Ø bester Treffer',avg('c'),avg('v'),randAvg],['Ziehungen ≥3',sum('c','ge3'),sum('v','ge3'),rand('ge3')],['Ziehungen ≥4',sum('c','ge4'),sum('v','ge4'),rand('ge4')],['Ziehungen ≥5',sum('c','ge5'),sum('v','ge5'),rand('ge5')],['Ziehungen mit 6',sum('c','eq6'),sum('v','eq6'),rand('eq6')]];
  out.innerHTML='<div class="result"><b>'+n.toLocaleString('de-DE')+' Testziehungen · '+folds.length+' Zeitfenster</b><p class="small">Trainingsstart 1.000 Ziehungen, danach 100 neue Ziehungen je Fenster. COSMOS-Mix: 35 % Häufigkeit, 30 % Paar-Netzwerk, 25 % Kalman, 10 % Spektrum (standardisierte Merkmale).</p><div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse"><tr><th align="left">Kennzahl</th><th align="right">COSMOS</th><th align="right">V17</th><th align="right">Zufall Ø</th></tr>'+rows.map((r,i)=>'<tr><td>'+r[0]+'</td><td align="right">'+(i===0?fnum(r[1]):fn(r[1]))+'</td><td align="right">'+(i===0?fnum(r[2]):fn(r[2]))+'</td><td align="right">'+(i===0?fnum(r[3]):fn(r[3]))+'</td></tr>').join('')+'</table></div><p class="small">Der Mix ist ein experimenteller Kandidat. Gewichte wurden nicht anhand eines separaten Validierungsdatensatzes optimiert; deshalb ist dies ein Entwicklungs-Backtest, kein unabhängiger Nachweis. Keine p-Wert- oder Gewinnversprechen.</p><details><summary>Testfenster anzeigen</summary>'+folds.map((f,i)=>'<div class="tip"><span>'+f.from+' bis '+f.to+'</span><span class="small">COSMOS ≥3: '+f.c.ge3+' · V17 ≥3: '+f.v.ge3+'</span></div>').join('')+'</details></div>';
  status.textContent='Abgeschlossen. V17 und Quelldaten blieben unverändert.';
 }catch(e){status.textContent='COSMOS-Walk-forward fehlgeschlagen: '+e.message;}
 finally{button.disabled=false;}
}

document.addEventListener('DOMContentLoaded',()=>{const b=$('#runCosmos');if(b)b.addEventListener('click',run);const w=$('#runCosmosWalk');if(w)w.addEventListener('click',runCosmosWalkForward);});
})();
