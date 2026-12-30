// Node 18+. Run in the repo with a local allcurves directory as argument.
// No network use. The expected ecdata checkout is recorded in catalogue.json.
import {readFileSync} from "node:fs";
import {join} from "node:path";
import assert from "node:assert/strict";

function scanBlock(raw, low, high, selected=new Set()) {
  const bad = new Uint8Array(high+1);
  for (let i=2;i*i<=high;i++)
    for (let k=i*i;k<=high;k+=i*i) bad[k]=1;
  const res={low,high,rows:0,semistable:0,exceptions:0,rankMax:[0,0,0],example:['','',''],topMax:[0,0,0],topExample:['','',''],hits:[0,0,0],subset:[], maxCommon:0, maxTopGcd:0};
  function gcd(a,b) {while(b) [a,b]=[b,a%b]; return a;}
  let last=low, primes=[],label="";
  for(const line of raw.trim().split('\n')){
    const N=Number(line.slice(0,line.indexOf(" ")));
    if (!Number.isInteger(N)||N<last||N>high) throw Error("unexpected conductor "+line);
    res.rows++;
    if (bad[N]) continue;
    const m=line.match(/^(\d+) ([a-z]+) (\d+) \[([^ \]]+)\]/);
    if (!m) throw Error(line);
    if (N!==last || !primes.length) {
      primes=[];let v=N;
      for(let p=2;p*p<=v;p++) if (v%p===0) {primes.push(p);v/=p;}
      if (v>1)primes.push(v);
      last=N;
    }
    label=m[1]+m[2]+m[3];
    const [a,b,c,d,e]=m[4].split(',').map(BigInt);
    const b2=a*a+4n*b, b4=a*c+2n*d, b6=c*c+4n*e;
    const A=b2*b2-24n*b4, B=-(b2**3n)+36n*b2*b4-216n*b6;
    const delta=(A**3n-B*B)/1728n;
    let D=delta<0n?-delta:delta, y6=1n, common=0;
    if (!D) throw Error(label);
    const places=primes.map(q=>{
      const p=BigInt(q);let j=0;
      while(D%p===0n){D/=p;j++;}
      if (!j||A%p===0n)throw Error(label);
      if (j>6)y6*=p**BigInt(j-6);
      common=gcd(common,j);
      return [j,q];
    }).sort((x,y)=>y[0]-x[0]||x[1]-y[1]);
    if (D!==1n) throw Error(label);
    res.semistable++;
    res.maxCommon=Math.max(common,res.maxCommon);
    if(places.length>=3)res.maxTopGcd=Math.max(res.maxTopGcd,gcd(gcd(places[0][0],places[1][0]),places[2][0]));
    const exc=y6>BigInt(N);
    if (exc)res.exceptions++;
    for (let i=0;i<3;i++){
      const j=places[i]?.[0]??0;
      if(j>res.rankMax[i]){res.rankMax[i]=j;res.example[i]=label;}
      if(exc&&j>res.topMax[i]){res.topMax[i]=j;res.topExample[i]=label;}
      if(exc&&j>6) res.hits[i]++;
    }
    if (selected.has(N))res.subset.push([label,N,String(A),String(B),String(delta),String(y6),...places.slice(0,3).map(x=>x[0])]);
  }
  return res;
}

function summary(blocks) {
  const sum = f => blocks.reduce((a,b)=>a+f(b),0);
  const rank = key=>[0,1,2].map(i=>{
    const best=blocks.reduce((a,b)=>b[key][i]>a[key][i]?b:a);
    return [best[key][i],best[key==="rankMax"?"example":"topExample"][i]];
  });
  return {rows:sum(b=>b.rows), semistable:sum(b=>b.semistable), exceptions:sum(b=>b.exceptions),
          rankMax:rank("rankMax"),exceptMax:rank("topMax"),hits:[0,1,2].map(i=>sum(b=>b.hits[i]))};
}

function sameSupport(rows) {
  function report(data){
    return {count:data.length,rankMax:[6,7,8].map(i=>{
      const best=data.reduce((a,b)=>(b[i]||0)>(a[i]||0)?b:a);
      return [best[i],best[0]];
    }),hits:[6,7,8].map(i=>data.filter(r=>r[i]>6).length)};
  }
  return {all:report(rows), exceptions:report(rows.filter(r=>BigInt(r[5])>BigInt(r[1])))};
}

const read = path => readFileSync(path,"utf8");
const expected=JSON.parse(read("catalogue.json"));
const curves=read("exceptions41.csv").trim().split("\n").slice(1).map(s=>s.split(","));
const conductors=new Set(curves.map(r=>Number(r[3])));
assert.equal(conductors.size,39);
assert.equal(curves.length,41);
assert.equal(expected.blocks.length,50);
assert.deepEqual(summary(expected.blocks),expected.overall);

if (process.argv.length===2) {
  console.log("Recombined stored block counts only. To rescan, supply the allcurves directory.");
  console.log(expected.overall);
} else {
  const subset=[], blocks=[];
  for(let i=0;i<50;i++){
    const low=10000*i, high=low+9999;
    const name="allcurves."+String(low).padStart(5,"0")+"-"+String(high).padStart(5,"0");
    const {subset:matched,...rest}=scanBlock(read(join(process.argv[2],name)),low,high,conductors);
    subset.push(...matched);
    const row={...rest,name};
    assert.deepEqual(row,expected.blocks[i]);
    blocks.push(row);
  }
  for(const [A,B,D,N,Y,,,,,,label] of curves) {
    const matches=subset.filter(r=>r[1]===Number(N)&&r[2]===A&&r[3]===B&&r[4]===D&&r[5]===Y);
    assert.equal(matches.length,1);
    assert.equal(matches[0][0],label);
  }
  assert.deepEqual(sameSupport(subset),expected.same39);
  console.log(summary(blocks),sameSupport(subset));
}
