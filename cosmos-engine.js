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
 const out=[];for(let k=1;k<=Math.floor(size/2);k++)out.push({k,period:size/k,power:(re[k]*re[k]+im[k]*im[k])/n});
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
  const mc=monteCarlo(events,5000,490049);
  const topFreq=Array.from({length:49},(_,i)=>i+1).sort((a,b)=>freq[b]-freq[a]||a-b).slice(0,10);
  const topGraph=graph.edges.slice(0,5).map(e=>e.a+'–'+e.b+' ('+e.w+'×)').join(', ');
  out.innerHTML='<div class="result"><b>Datengrundlage</b><p>'+data.length.toLocaleString('de-DE')+' Ziehungen · '+data[0].date+' bis '+data[data.length-1].date+'</p><div class="tip"><span>Häufigste Zahlen (rein historisch)</span><b>'+topFreq.join(', ')+'</b></div><div class="tip"><span>Stärkste Zahlenpaare im Netzwerk</span><b>'+topGraph+'</b></div><div class="tip"><span>Stärkste DFT-Spektralpeaks</span><b>'+peaks.map(x=>x.n+': Periode '+fmt(x.peak.period)).join(' · ')+'</b></div><div class="tip"><span>Kalman-Schätzer – höchste geglättete Raten</span><b>'+kalman.slice(0,5).map(x=>x.n+' ('+fmt(x.rate*100)+' %)').join(' · ')+'</b></div><div class="tip"><span>Monte-Carlo-Nullmodell für Zahl 1</span><b>p≈'+fmt(mc.p)+' (Lag-1='+fmt(mc.observed)+')</b></div><p class="small">Interpretation: Das Netzwerk zählt gemeinsame Vorkommen, die DFT sucht periodische Komponenten und der Kalman-Filter glättet eine zeitabhängige Trefferquote. Der Monte-Carlo-Wert ist ein Permutationstest auf serielle Abhängigkeit (Lag-1-Autokorrelation) der Zahl 1, kein Nachweis eines Musters. Bei 49 Zahlen und vielen getesteten Frequenzen wären Mehrfachtests und unabhängige Validierung zwingend.</p><p class="small">Wichtig: Diese erste COSMOS-Version ist ein Diagnose-Labor, noch keine freigegebene Tippstrategie. Die Methoden dürfen erst nach vorab festgelegter Walk-forward-Prüfung mit V17 und Zufallsportfolios bewertet werden.</p></div>';
  status.textContent='COSMOS-Analyse abgeschlossen. Keine Daten oder V17-Tippfelder wurden verändert.';
 }catch(e){status.textContent='COSMOS-Analyse fehlgeschlagen: '+e.message;}
 finally{btn.disabled=false;}
}

function makeBalancedPortfolio(order){
 const out=[];
 for(let i=0;i<48;i++){
  const numbers=Array.from({length:6},(_,j)=>order[(i*6+j*8)%49]).sort((a,b)=>a-b);
  out.push({numbers});
 }
 return out;
}
function buildCosmosPortfolios(train){
 const freq=Array(50).fill(0),edge=Array.from({length:50},()=>Array(50).fill(0));
 for(const d of train){const ns=d.numbers;for(const n of ns)freq[n]++;for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){edge[ns[i]][ns[j]]++;edge[ns[j]][ns[i]]++;}}
 const rows=[];
 for(let n=1;n<=49;n++){
  const events=train.map(d=>d.numbers.includes(n)?1:0),recent=events.slice(-256),mu=recent.reduce((a,b)=>a+b,0)/recent.length;
  rows.push({n,f:freq[n],k:kalmanRate(events).rate,g:edge[n].reduce((a,b)=>a+b,0),s:dftPower(recent.map(v=>v-mu)).slice(0,1)[0]?.power||0});
 }
 const rank=key=>rows.slice().sort((a,b)=>b[key]-a[key]||a.n-b.n).map(x=>x.n);
 return {
  frequency:makeBalancedPortfolio(rank('f')),
  network:makeBalancedPortfolio(rank('g')),
  kalman:makeBalancedPortfolio(rank('k')),
  spectral:makeBalancedPortfolio(rank('s'))
 };
}
function runCosmosWalkForward(){
 const button=$('#runCosmosWalk'),status=$('#cosmosWalkStatus'),out=$('#cosmosWalkResult');
 if(!button||!Array.isArray(history)||history.length!==5074||!Array.isArray(T)||T.length!==48){status.textContent='Benötigt werden 5.074 Ziehungen und 48 V17-Felder.';return;}
 button.disabled=true;status.textContent='COSMOS wird in chronologischen Trainings- und Testfenstern geprüft …';
 try{
  const folds=[],startSize=1000,testSize=100,total=history.length;
  for(let start=startSize;start<total;start+=testSize){
   const train=history.slice(0,start),test=history.slice(start,Math.min(start+testSize,total));
   const portfolios=buildCosmosPortfolios(train),v17=scorePortfolioOn(T,test);
   const scores={};for(const key of Object.keys(portfolios))scores[key]=scorePortfolioOn(portfolios[key],test);
   const rng=seededRandom(490490+start),random=[];
   for(let i=0;i<10;i++)random.push(scorePortfolioOn(createRandomPortfolio(rng),test));
   const mean=k=>random.reduce((a,x)=>a+x[k],0)/random.length;
   folds.push({from:test[0].date,to:test[test.length-1].date,n:test.length,scores,v17,random:{avg:mean('avg'),ge3:mean('ge3'),ge4:mean('ge4'),ge5:mean('ge5'),eq6:mean('eq6')}});
  }
  const n=folds.reduce((a,f)=>a+f.n,0),avg=(key)=>folds.reduce((a,f)=>a+f.scores[key].avg*f.n,0)/n;
  const sum=(key,metric)=>folds.reduce((a,f)=>a+f.scores[key][metric],0);
  const vavg=folds.reduce((a,f)=>a+f.v17.avg*f.n,0)/n,rsavg=folds.reduce((a,f)=>a+f.random.avg*f.n,0)/n;
  const vsum=metric=>folds.reduce((a,f)=>a+f.v17[metric],0),rsum=metric=>folds.reduce((a,f)=>a+f.random[metric],0);
  const labels={frequency:'Häufigkeit',network:'Zahlen-Netzwerk',kalman:'Kalman',spectral:'Spektral'};
  const fn=x=>Math.round(x).toLocaleString('de-DE'),fnum=x=>fmt(x);
  const rows=['frequency','network','kalman','spectral'].map(key=>({key,label:labels[key],avg:avg(key),ge3:sum(key,'ge3'),ge4:sum(key,'ge4'),ge5:sum(key,'ge5'),eq6:sum(key,'eq6')}));

  out.innerHTML='<div class="result"><b>'+n.toLocaleString('de-DE')+' Testziehungen · '+folds.length+' Zeitfenster</b><p class="small">Trainingsstart 1.000 Ziehungen, danach 100 neue Ziehungen je Fenster. Vier getrennte Experimente: Häufigkeit, Paar-Netzwerk, Kalman-Glättung und Spektralanalyse. Alle erzeugen gleich strukturierte Portfolios mit 48 Feldern und ausgewogener Zahlennutzung.</p><div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse"><tr><th align="left">Modell</th><th align="right">Ø Treffer</th><th align="right">≥3</th><th align="right">≥4</th><th align="right">≥5</th><th align="right">6</th></tr>'+rows.map(r=>'<tr><td>'+r.label+'</td><td align="right">'+fnum(r.avg)+'</td><td align="right">'+fn(r.ge3)+'</td><td align="right">'+fn(r.ge4)+'</td><td align="right">'+fn(r.ge5)+'</td><td align="right">'+fn(r.eq6)+'</td></tr>').join('')+'<tr><th>V17</th><th align="right">'+fnum(vavg)+'</th><th align="right">'+fn(vsum('ge3'))+'</th><th align="right">'+fn(vsum('ge4'))+'</th><th align="right">'+fn(vsum('ge5'))+'</th><th align="right">'+fn(vsum('eq6'))+'</th></tr><tr><th>Zufall Ø</th><th align="right">'+fnum(rsavg)+'</th><th align="right">'+fn(rsum('ge3'))+'</th><th align="right">'+fn(rsum('ge4'))+'</th><th align="right">'+fn(rsum('ge5'))+'</th><th align="right">'+fn(rsum('eq6'))+'</th></tr></table></div><p class="small">Alle Modelle sind vorläufige Diagnoseversuche. Die vier Varianten werden getrennt ausgewertet; es gibt keine nachträgliche Gewichtungsoptimierung. Ergebnisse sind historische Tests, keine Prognose künftiger Ziehungen.</p><details><summary>Testfenster anzeigen</summary>'+folds.map(f=>'<div class="tip"><span>'+f.from+' bis '+f.to+'</span><span class="small">Netzwerk ≥3: '+f.scores.network.ge3+' · Kalman ≥3: '+f.scores.kalman.ge3+' · V17 ≥3: '+f.v17.ge3+'</span></div>').join('')+'</details></div>';
  status.textContent='Abgeschlossen. V17 und Quelldaten blieben unverändert.';
 }catch(e){status.textContent='COSMOS-Walk-forward fehlgeschlagen: '+e.message;}
 finally{button.disabled=false;}
}

document.addEventListener('DOMContentLoaded',()=>{const b=$('#runCosmos');if(b)b.addEventListener('click',run);const w=$('#runCosmosWalk');if(w)w.addEventListener('click',runCosmosWalkForward);});
})();
