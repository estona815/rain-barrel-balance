import random,sys
from pathlib import Path
from decimal import Decimal as D,getcontext
from playwright.sync_api import sync_playwright
getcontext().prec=60
# Forward simulation independent of the page's backward reserve calculation.
# If the entire demand fits in the barrel, increasing capacity cannot help.
def minimum(rain, area, rate, demand):
    def covers(capacity):
        stock = D(0)
        for mm in rain:
            stock = min(capacity, stock + mm * area * rate / 100) - demand
            if stock < 0:
                return False
        return True

    lo, hi = 0, int((demand * len(rain)).to_integral_value(rounding="ROUND_CEILING"))
    if not covers(hi):
        return "A bigger empty barrel cannot cover every day"
    if not demand:
        return "No storage required"
    while lo < hi:
        mid = (lo + hi) // 2
        if covers(mid):
            hi = mid
        else:
            lo = mid + 1
    return f"{lo:,} L minimum for this sequence"


if not __debug__:
    raise RuntimeError("Run with assertions enabled")
with sync_playwright() as w:
    b=w.chromium.launch()
    for width in (320,1280):
        p=b.new_page(viewport=dict(width=width,height=900))
        p.set_default_timeout(3000)
        p.goto(sys.argv[1] if len(sys.argv)>1 else Path('exact.html').resolve().as_uri())
        p.context.set_offline(True)
        def submit():p.get_by_text('Compare barrels',exact=True).click()
        def fits():assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert '35 L unmet' in p.inner_text('#summary')
        for field in ('capA','capB','area','demand','rate','rain'):
            p.fill('#'+field,'');submit();assert p.is_hidden('#results')
            p.click('#example')
            assert p.inner_text('#summary')=='A: 0.001 L unmet · 57.001 L spilled. B: 0 L unmet · 57 L spilled.'
        fits()
        p.fill('#rate','101');p.click('#late');assert p.is_hidden('#results')
        p.fill('#rate','80');submit();assert 'By day 1' in p.inner_text('#why')
        p.fill('#rain','1,,1');submit();assert p.is_visible('#error') and p.is_hidden('#results')
        p.click('#example');p.fill('#demand','0');submit();assert 'No storage' in p.inner_text('#limit')
        rng=random.Random(157)
        cases=[['0.000001','0.000001','0.000001','0.000001','1','2'],['1000000000','1000000000','100','1','1','1000000000']]
        for _ in range(100):
            vals=[str(D(rng.randint(0,n))/1000) for n in [90000,100000,60000,200000,200000]]
            cases.append([','.join(str(D(rng.randint(0,3000))/100) for i in range(6)),*vals])
        # Exercise feasible sequences on both sides of whole-litre boundaries.
        # An initial 192 L covers three dry-day withdrawals of up to 45.000001 L.
        original = len(cases)
        for day in range(1, 46):
            for delta in ('-0.000001', '0', '0.000001'):
                cases.append(['12,0,0,6,0','20','80',str(day+D(delta)),'134.999','135'])
        cases.extend([['0,0','20','80','0','1','2'], ['0,12','20','80','45','1','2']])
        output=p.evaluate("""cases=>cases.map(vals=>{
   ['rain','area','rate','demand','capA','capB'].forEach((id,i)=>document.getElementById(id).value=vals[i]);
   document.getElementById('inputs').requestSubmit();
   if(document.getElementById('results').hidden)throw Error('missing results');
   return [document.getElementById('limit').textContent, Array.from(document.querySelectorAll('#rows tr'),r=>Array.from(r.cells,c=>c.textContent.replaceAll(',','')))]
  })""",cases)
        assert len(output)==len(cases)
        for (rain,*fields),(limit,table) in zip(cases,output):
            area,rate,demand,a,c=map(D,fields);stores=[D(0),D(0)]
            days=list(map(D,rain.split(',')))
            assert len(table)==len(days)
            assert limit==minimum(days,area,rate,demand), (rain,fields,limit)
            for i,mm in enumerate(days):
                expected=[D(i+1),mm]
                for j,capacity in enumerate((a,c)):
                    available=stores[j]+mm*area*rate/100
                    overflow=max(0,available-capacity);supplied=min(demand,available-overflow)
                    stores[j]=available-overflow-supplied
                    expected.extend([overflow,demand-supplied,stores[j]])
                assert list(map(D,table[i]))==expected
        fits()
        print(width, original, 'original cases,', sum(len(t) for _,t in output[:original]), 'original rows;', len(output), 'total thresholds,', sum(len(t) for _,t in output), 'total rows matched')
        p.close()
