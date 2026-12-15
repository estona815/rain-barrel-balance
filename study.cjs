// Independent forward search over integer litre sizes, with tenths of a litre as the unit.
const {minimumLitres:f}=require('./threshold.js'),assert=require('node:assert/strict');
let n=0,late=0;
for(let i=0;i<6**5;i++){
 const rain=i.toString(6).padStart(5,'0').split('').map(Number);
 for(let d of [0,1,2,3,5]){
  let expected=-1;
  for(let c=0;c<=d*5;c++){
   let s=0;
   if(rain.every(v=>(s=Math.min(c*10,s+v*8)-10*d)>=0)){expected=c;break}
  }
  const a=f(rain,1,80,d);
  if(expected<0){assert.equal(a.kind,'late');late++}
  else assert.equal(a.litres,expected);
  n++;
 }
}
assert.equal(f(['0.1','0.2'],'10','100','1').litres,1);
assert.equal(f([2],1,100,'1.000001').litres,2);
assert.equal(f([2],1,100,'1.0000001').kind,'precision');
console.log(n,late)
