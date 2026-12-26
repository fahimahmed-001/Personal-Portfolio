"""Rebuild data.json, the page's data, from OSHA's Severe Injury Reports CSV.

python build_data.py path/to/January2015toJanuary2026.csv

It groups causes, defines the four emerging sectors, places 149 other industries
by principal component analysis, and finds the closest match for each sector.
The five false solar matches are row numbers in the January 2015 to January 2026
file, so a newer file needs a fresh check.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).parent
d = pd.read_csv(sys.argv[1], encoding='latin1', low_memory=False)
d['y'] = pd.to_datetime(d.EventDate).dt.year
ev=d.Event.astype(str);et=d.EventTitle.str.strip()
old=set(zip(ev[d.y<=2022],et[d.y<=2022]));isold=pd.Series([k in old for k in zip(ev,et)])
C=['Running machinery','Pinched or crushed between objects','Struck by or against an object','Fall from a height or lower level','Fall on the same level','Other slip, trip or jump','Vehicle incident','Environmental heat','Contact with something hot or cold','Fumes, chemicals and other exposures','Electricity','Fire or explosion','Overexertion or body motion','Violence, people or animals','Collapse or cave-in','Cause not specified']
def cause(e,o):
    a=e[:2];b=e[:3]
    if a[0]=='1':return 13
    if a[0]=='2':return 6
    if a[0]=='3':return 11
    if a[0]=='7':return 12
    if a[0]=='5':return 10 if a=='51' else 7 if b=='531' else 8 if a=='53' else 9
    if a[0]=='4':
        if o:return 4 if a=='42' else 3 if a=='43' else 5
        return 3 if a=='41' else 4 if a=='43' else 5
    if a[0]=='6':
        if o:
            if b=='641' or e=='6311':return 0
            return {'64':1,'62':2,'63':2,'65':14,'61':2}.get(a,15)
        if a=='65':return 2 if b=='655' else 0
        if a=='66':return 1 if b=='664' else 2
        return {'64':2,'61':13,'62':13,'63':14}.get(a,15)
    return 15
d['c']=[cause(e,o) for e,o in zip(ev,isold)]

n=d['Primary NAICS'].astype(str).str.replace('.0','',regex=False)
l=d['Final Narrative'].str.replace(r'\s+',' ',regex=True).str.lower()
has=lambda r:l.str.contains(r,regex=True)
# The four sectors: industry codes, plus report text for solar and wind
sol=has(r'\bsolar\b|photovoltaic');EX=[84374,32635,68385,97187,13426]
S={'wh':n.str.contains('^49[23]'),'solar':(n.str.contains('^221114')|sol)&~d.index.isin(EX),'wind':n.str.contains('^221115')|has('wind turbine|wind tower|wind farm'),'batt':n.str.contains('^33591')}
own=S['wh']|S['solar']|S['wind']|S['batt'];n4=n.str[:4]
T='''1114 Greenhouses and nurseries|1121 Cattle ranching|1123 Poultry and egg farming|1151 Crop support services|2111 Oil and gas extraction|2131 Oil, gas and mining support|2211 Electric power (other)|2361 Home building|2362 Commercial building|2371 Utility line construction|2373 Highway and bridge building|2379 Other heavy construction|2381 Foundation, framing and roofing trades|2382 Electrical, plumbing and HVAC trades|2383 Building finishing trades|2389 Other specialty trades|3111 Animal food making|3112 Grain and oilseed milling|3113 Sugar and candy making|3114 Fruit and vegetable processing|3115 Dairy products|3116 Meat and poultry processing|3118 Bakeries and tortillas|3119 Other food making|3121 Beverage making|3211 Sawmills|3212 Plywood and engineered wood|3219 Other wood products|3221 Pulp and paper mills|3222 Paper products|3231 Printing|3241 Petroleum and coal products|3251 Basic chemicals|3252 Resins and synthetic fibers|3253 Fertilizer and pesticides|3254 Medicines|3255 Paints and adhesives|3256 Soaps and cleaners|3259 Other chemicals|3261 Plastics products|3262 Rubber products|3271 Clay products|3272 Glass|3273 Cement and concrete products|3279 Other mineral products|3311 Iron and steel mills|3312 Steel products|3313 Aluminum|3314 Other nonferrous metals|3315 Foundries|3321 Forging and stamping|3323 Structural metals|3324 Boilers and tanks|3326 Springs and wire|3327 Machine shops|3328 Metal coating|3329 Other metal products|3331 Farm and construction machinery|3332 Industrial machinery|3333 Commercial machinery|3334 HVAC equipment|3335 Metalworking machinery|3336 Engines and turbines|3339 Other machinery|3344 Electronic components|3345 Instruments|3353 Electrical equipment|3359 Other electrical equipment|3361 Motor vehicles|3362 Vehicle bodies and trailers|3363 Vehicle parts|3364 Aerospace|3366 Ship and boat building|3371 Household furniture|3372 Office furniture|3391 Medical equipment|3399 Other manufacturing|4231 Vehicle wholesale|4233 Lumber wholesale|4235 Metal wholesale|4236 Electrical goods wholesale|4237 Hardware and plumbing wholesale|4238 Machinery wholesale|4239 Other durable goods wholesale|4244 Grocery wholesale|4245 Farm product wholesale|4246 Chemical wholesale|4248 Beer and wine wholesale|4249 Other nondurable wholesale|4411 Car dealers|4413 Auto parts stores|4441 Building supply stores|4451 Grocery stores|4452 Specialty food stores|4461 Pharmacies|4471 Gas stations|4481 Clothing stores|4511 Hobby and sporting stores|4521 Department stores (older code)|4522 Department stores|4523 Warehouse clubs and supercenters|4529 General stores (older code)|4539 Other stores|4811 Airlines|4841 General freight trucking|4842 Specialized trucking|4881 Airport services|4883 Port services|4885 Freight arrangement|4911 Postal service|5171 Wired telecom (older code)|5179 Other telecom|5311 Property leasing|5313 Property management|5321 Vehicle rental|5324 Machinery rental|5413 Engineering services|5416 Consulting (mainly logistics)|5419 Other professional services|5612 Facilities support|5613 Staffing agencies|5614 Business support|5616 Security services|5617 Cleaning and landscaping|5619 Other support services|5621 Waste collection|5622 Waste treatment|5629 Recycling and cleanup|6113 Colleges|6211 Doctors' offices|6214 Outpatient care|6216 Home health care|6221 Hospitals|6231 Nursing homes|6232 Disability care homes|6233 Senior living|6241 Family services|7131 Amusement parks|7139 Other recreation|7211 Hotels|7222 Limited-service eating (older code)|7223 Catering and food contractors|7225 Restaurants|8111 Vehicle repair|8113 Machinery repair|8123 Laundries|9211 General government|9221 Police, fire and prisons|9281 Defense and foreign affairs'''
T={x[:4]:x[5:] for x in T.split('|')}
cnt=lambda m:np.array([int((d.c[m]==i).sum()) for i in range(15)])
v=n4[~own&(n.str.len()>=4)].value_counts();ks=sorted(v[v>=150].index);assert set(ks)==set(T),(set(ks)^set(T))
I=[(k,T[k],cnt(~own&(n4==k))) for k in ks]
h=lambda c:np.sqrt((c)/c.sum(axis=-1,keepdims=True))
X=np.array([h(c) for _,_,c in I]);mu=X.mean(0);U,s,Vt=np.linalg.svd(X-mu,full_matrices=False);ve=s**2/(s**2).sum()
for a in range(3):
    if Vt[a][np.abs(Vt[a]).argmax()]<0:Vt[a]*=-1
pj=lambda c:(h(c)-mu)@Vt[:3].T
rng=np.random.default_rng(7);out={}
for k,m in S.items():
    c=cnt(m);dist=np.sqrt(((h(c)-X)**2).sum(1)/2);o=dist.argsort()[:5]
    B=rng.multinomial(c.sum(),c/c.sum(),2000);bd=((h(B)[:,None]-X[None])**2).sum(2);bn=bd.argmin(1);f=np.bincount(bn,minlength=len(X))/2000
    top5=(bd.argsort(1)[:,:5]);t5=np.array([(top5==j).any(1).mean() for j in range(len(X))])
    ref=I[o[0]][2];sim=rng.multinomial(c.sum(),ref/ref.sum(),5000);sd=np.sqrt(((h(sim)-X[o[0]])**2).sum(1)/2);pv=(1+(sd>=dist[o[0]]).sum())/5001
    out[k]=dict(first=round(float(f[o[0]]),2),ch=round(float(np.median(sd)),3),pv=round(float(pv),4),c=c.tolist(),n=int(m.sum()),near=[[int(j),round(float(dist[j]),3),round(float(t5[j]),2)] for j in o],p=pj(c).round(4).tolist(),b=pj(B[:80]).round(3).tolist())
allc=cnt(d.c>=0)
W={'Ladder':'ladder','Forklift':'forklift','Roof':r'\broof','Warehouse':'warehouse','Power line':'power ?line','Battery':r'\bbatter(?:y|ies)\b','Oil or gas well':r'\b(?:oil|gas) well|well ?site|wellhead','Solar panel or system':r'\bsolar\b|photovoltaic','Robot':r'\brobot','Wind turbine or tower':'wind turbine|wind tower|wind farm','Substation':'substation','Electric vehicle or charger':r'electric vehicle|\bev charg|electric car','Data center':r'data ?-?cent(?:er|re)'}
wc=[[k,int(has(r).sum())] for k,r in W.items()]
json.dump(dict(I=[[k,t_,c.tolist(),pj(c).round(4).tolist()] for k,t_,c in I],S=out,all=allc.tolist(),V=(Vt[:3].T).round(4).tolist(),ve=ve[:3].round(4).tolist(),w=wc,N=len(d)),open(HERE/'data.json','w'),separators=(',',':'))

for k,s in out.items():
    j,dist,_=s['near'][0]
    print(f"{k}: {s['n']:,} reports; closest is {I[j][1]} ({1-dist:.0%} similar), chance test p = {s['pv']}")
print(f"Three map directions keep {ve[:3].sum():.0%} of the variation; {wc[-1][1]} report names a data center")
