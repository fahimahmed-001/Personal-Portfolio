"""Rebuild data.json, the page's data, from OSHA's Severe Injury Reports CSV.

python build_data.py data/January2015toJanuary2026.csv

It merges OSHA's old and 2024 injury codes into shared body parts and causes,
groups industries by NAICS code, and adds 70 hand-picked reports with the
employer, place and date left out. The picks are row numbers in the January
2015 to January 2026 file, so a newer file needs new picks.
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
d=pd.read_csv(sys.argv[1],encoding='latin1',low_memory=False)
dt=pd.to_datetime(d.EventDate);d['y']=dt.dt.year
pt=d['Part of Body Title'].str.strip().str.replace('  ',', ')
def zone(t):
    l=t.lower()
    if 'body systems'==l:return 'sys'
    if re.search(r'nonclass|part of body, unsp|prosthetic',l):return 'unk'
    own=[('hand',r'^(hand\(s\) and finger|thumb\(s\) and finger|hand\(s\), finger)'),('arm',r'^elbow\(s\) and arm'),('leg',r'^knee\(s\) and leg'),('foot',r'^foot \(feet\) and toe'),('face',r'^nose and mouth')]
    for z,r in own:
        if re.search(r,l):return z
    if re.search(r'multiple body|whole body|body systems and|upper and lower|hands and feet|upper extrem|lower extrem|trunk|head and|head, neck|neck and|neck, shoulder|shoulder\(s\) and|back and|(hand|wrist|ankle|hip|foot)\s?\(\w+\) and|foot\(feet\) and',l):return 'multi'
    for z,r in [('face',r'face|facial|\bear|eye|nose|mouth|lip\(|tongue|tooth|cheek|jaw|forehead'),('head','head|brain|skull|scalp|crani'),('neck','neck'),('shoulder','shoulder'),('wrist','wrist'),('hand','hand|finger|thumb'),('arm',r'\barm|elbow|forearm'),
      ('back','back|thoracic|lumbar|sacral|coccy'),('chest','chest|lung|heart|rib|respir'),('abdomen','abdom|stomach|spleen|liver|pancreas|digest|intest|kidney|colon'),('hip','hip|pelvi|buttock|groin|scrot|testis'),
      ('ankle','ankle'),('foot',r'foot|toe|sole|heel|arch\('),('leg','leg|thigh|knee')]:
        if re.search(r,l):return z
    raise Exception(t)
m={t:zone(t) for t in pt.unique()};d['z']=pt.map(m)

def sub(z,t):
    l=t.lower()
    R={'hand':[('Fingertip or nail',r'tip|fingernail\(s\), nailbed'),('Fingers and thumb','^finger|^thumb|^other finger'),('Hand','.')],
    'leg':[('Thigh','^thigh'),('Knee',r'^knee\(s\)$'),('Lower leg','^lower leg'),('Leg, spot not given','.')],
    'foot':[('Toes','^toe'),('Heel and sole','heel|sole|ball|arch'),('Foot','.')],
    'arm':[('Upper arm','^upper'),('Elbow',r'^elbow\(s\)$'),('Forearm','^forearm'),('Arm, spot not given','.')],
    'back':[('Lower back','lumbar|sacral|coccy'),('Upper back','thoracic'),('Back, spot not given','.')],
    'head':[('Brain','brain'),('Skull','skull'),('Scalp','scalp'),('Head, spot not given','.')],
    'face':[('Eyes','^eye'),('Jaw and mouth','jaw|mouth|lip|tongue|tooth'),('Nose','^nose'),('Forehead and cheeks','forehead|cheek'),('Ears',r'^ear\('),('Face, spot not given','.')],
    'hip':[('Hip','^hip'),('Pelvis','^pelvis'),('Buttocks and groin','buttock|groin|scrot|testis'),('Pelvic area, spot not given','.')],
    'chest':[('Ribs','^rib'),('Heart','heart'),('Lungs','lung|respir'),('Chest, spot not given','.')]}.get(z)
    return next((n for n,r in R if re.search(r,l)),'') if R else ''
sm={t:sub(m[t],t) for t in m};d['s']=pt.map(sm)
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

I=['Food and drink manufacturing','Metal and machinery manufacturing','Wood, paper and furniture making','Plastics, chemicals and minerals','Other manufacturing','Construction','Transport','Warehousing and delivery','Wholesale','Retail','Health and social care','Staffing, cleaning and waste services','Oil, gas and mining','Farming, forestry and fishing','Utilities','Hotels, food service and leisure','Government','Other services']
def ind(n):
    n=str(n);a=n[:2];b=n[:3]
    if a in('31','32','33'):
        return 0 if b in('311','312') else 1 if b in('331','332','333','336') else 2 if b in('321','322','337') else 3 if b in('324','325','326','327') else 4
    return {'23':5,'48':6,'49':7,'42':8,'44':9,'45':9,'62':10,'56':11,'21':12,'11':13,'22':14,'71':15,'72':15,'92':16}.get(a,17)
d['i']=d['Primary NAICS'].map(ind)
d['a']=(d.Amputation>0)*1;d['h']=(d.Hospitalized>0)*1
Z=['hand','face','head','neck','shoulder','arm','wrist','chest','abdomen','back','hip','leg','ankle','foot','sys','multi','unk'];d['zi']=d.z.map(Z.index)
g=d.groupby(['zi','i','c']).agg(n=('a','size'),a=('a','sum'),h=('h','sum')).reset_index().values.tolist()
yr=d.groupby(['zi','i','c','y']).size().reset_index().values.tolist()
S=sorted(x for x in d.s.unique() if x);s2=d[d.s!=''];sp=s2.groupby(['zi','i','c',s2.s.map(S.index)]).size().reset_index().values.tolist()
assert sum(r[3] for r in g)==len(d)==sum(r[4] for r in yr)
PICK={'hand':[32449,72521,92224,96106,55270],'face':[53191,38911,91750,67667,27081],'head':[97082,43437,79635,76793],'neck':[38395,63276,95031,46169],'shoulder':[53816,64396,95540,64157],'arm':[47684,20270,55696,20232,34679],'wrist':[56264,107631,14875,98120],'chest':[5921,82679,93272,47377,33505],'abdomen':[107093,29666,44386,87827],'back':[93319,46004,31043,36513],'hip':[62945,39242,43623,29119],'leg':[90004,78185,63680,59184,59068],'ankle':[93417,40945,61186,24367],'foot':[42300,85042,93450,51510],'sys':[94225,82570,77869,83969,58827],'multi':[17659,13373,62675,48065]}
MON='January|February|March|April|May|June|July|August|September|October|November|December'
def clean(t):
    t=re.sub(r'\s+',' ',t).strip()
    t=re.sub(rf'^(?:At|On|Around|About)\b[^,]*?(?:{MON}|\d:\d\d|[ap]\.?m\.?)[^,]*(?:, \d{{4}})?,\s*(?:at (?:about |approximately )?\d[^,]*,\s*)?','',t)
    return t[:1].upper()+t[1:]
st=[]
for z,l in PICK.items():
    for k in l:
        r=d.loc[k];assert r.z==z,(k,z,r.z);x=clean(r['Final Narrative']);assert not re.search(MON+r'|\d:\d\d',x),x
        st.append([Z.index(z),int(r.i),int(r.c),int(r.y),x])
f=lambda r:[int(x) for x in r]
json.dump(dict(Z=Z,I=I,C=C,S=S,cube=sum(map(f,g),[]),yr=sum(map(f,yr),[]),sp=sum(map(f,sp),[]),st=st),open(HERE/'data.json','w'),separators=(',',':'))
top=d[d.z=='hand'];mach=d[d.c==0]
print(f"{len(d):,} reports")
print(f"Hands and fingers: {len(top):,} ({len(top)/len(d):.0%}); {top.a.mean():.0%} involved an amputation")
print(f"Running machinery: {(mach.z=='hand').mean():.0%} to hands and fingers")
for name,z,c in(('Same-level falls to hips and pelvis','hip',4),('Overexertion to the back','back',12)):
    x=d[d.c==c];print(f"{name}: {(x.z==z).mean():.0%}")
w=d[d.i==2];print(f"Wood, paper and furniture making: {(w.z=='hand').mean():.0%} to hands and fingers")
