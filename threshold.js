// Integer fixed-point arithmetic keeps the whole-litre boundary exact.
function minimumLitres(rain, area, rate, demand) {
  const scale = 1000000n, unit = 100n * scale ** 3n;
  function fixed(raw) {
    const s = String(raw).trim();
    if (!/^(?:\d+\.?\d{0,6}|\.\d{1,6})$/.test(s) || Number(s)>1e9) return null;
    const [a,b=''] = s.split('.');
    return BigInt(a || '0')*scale + BigInt(b.padEnd(6,'0'));
  }
  const [a,r,d,...mm]=[area,rate,demand,...rain].map(fixed);
  if ([a,r,d,...mm].includes(null)) return {kind:'precision'};
  const use=d*(unit/scale);
  const capture=mm.map(v=>v*a*r);
  let balance=0n;
  for(let i=0;i<mm.length;i++){
    balance+=capture[i]-use;
    if(balance<0n) return {kind:'late',day:i+1};
  }
  let carry=0n, peak=0n, day=1;
  for(let i=mm.length-1;i>=0;i--){
    const needed=use+carry;
    if(needed>=peak){peak=needed;day=i+1}
    carry=needed>capture[i]?needed-capture[i]:0n;
  }
  return {kind:'ok',litres:Number((peak+unit-1n)/unit),day};
}
if(typeof module!=='undefined')module.exports={minimumLitres};
