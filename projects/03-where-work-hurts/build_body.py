"""Draw the front and back figures as SVG paths and save them to body.json.

pip install numpy scipy shapely, then: python build_body.py
The result is already pasted into index.html as G, so this is only needed to redraw the body.
"""
import json
from pathlib import Path
from shapely.geometry import Point,Polygon,box
from shapely.ops import unary_union as U
from shapely.affinity import scale
P=lambda x,y,r:Point(x,y).buffer(r,64)
def limb(*c):return U([U([P(*a),P(*b)]).convex_hull for a,b in zip(c,c[1:])])
import numpy as np
from scipy.interpolate import PchipInterpolator as Q
def sp(c,n=40):
    c=np.array(c,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(c[:,:2],axis=0).T))];u=np.linspace(0,t[-1],n);return [tuple(r) for r in np.c_[tuple(Q(t,c[:,k])(u) for k in range(c.shape[1]))]]
def smooth(g,r):return g.buffer(r).buffer(-2*r).buffer(r)
mir=lambda g:scale(g,-1,1,origin=(0,0))
def both(g):return U([g,mir(g)])
head=U([scale(P(0,38,27),1,1.22),limb((0,42,25.5),(0,66,14))]);ears=both(scale(P(27,46,5),.7,1.5))
half=[(0,80),(13,80),(14,90),(22,98),(44,105),(60,113),(58,150),(52,180),(44,222),(43,232),(47,254),(55,284),(58,312),(50,330),(0,334)]
half=sp(half,120)
torso=Polygon(half+[(-x,y) for x,y in reversed(half)])
neck=box(-13.5,62,13.5,104)
arm=limb(*sp([(56,125,18),(64,150,15.5),(73,182,13.3),(81,212,11.6),(88,236,12.6),(97,266,9.6),(105,294,7.6)]))
palm=limb((105,294,8),(109,306,11.5),(112,320,12.5))
F=[((102,326,3.9),(99,346,3.6),(97.5,357,3.2)),((109,328,4),(108,352,3.7),(107.5,365,3.3)),((116,327,3.9),(117.5,350,3.6),(118,361,3.2)),((122,323,3.6),(126,341,3.3),(127.5,350,2.9))]
thumb=((101,306,5),(92,322,4.4),(88.5,336,3.7))
hand=scale(U([palm,limb(*thumb)]+[limb(*f) for f in F]),1.14,1.14,origin=(105,294)).buffer(1.2).buffer(-1.2)
leg=limb(*sp([(30,312,27),(31.5,350,25),(31,400,19.5),(29.5,438,15.8),(32,475,17.8),(31,505,14.5),(29,542,9.6),(28.5,562,9.4)],60))
foot=limb(*sp([(28.5,556,9.4),(30,572,11),(34,586,13.5),(36,591,14)])).intersection(box(-9,540,70,598)).buffer(-3).buffer(3)
torso=torso.buffer(.05)
core=smooth(U([torso,neck,both(arm),both(leg)]),4).difference(Polygon([(-1,340),(1,340),(5,420),(-5,420)]))
body=U([U([core,head,ears]).buffer(3).buffer(-3),both(hand),both(foot)])
B=box
arms=both(Polygon([(43,90),(200,90),(200,400),(70,400),(54,165)]))
def cut(front):
    z={};R=body
    def take(n,g):
        nonlocal R
        z[n]=R.intersection(g);R=R.difference(g)
    H=U([head,ears]).buffer(.5)
    if front: take('face',Polygon([(-40,36),(-20,33),(0,32),(20,33),(40,36),(40,81),(-40,81)]).intersection(H))
    take('head',H); take('neck',B(-40,60,40,99))
    take('hand',both(Polygon([(75,304),(100,299),(140,293),(140,400),(75,400)])))
    take('wrist',both(Polygon([(84,284),(130,277),(140,294),(100,300),(75,304)])))
    take('shoulder',both(Polygon([(43,90),(120,90),(120,146),(47,152)])))
    take('arm',arms.intersection(B(-200,140,200,310)))
    take('foot',B(-90,571,90,620));take('ankle',B(-90,545,90,571))
    take('hip',Polygon([(-90,262),(90,262),(90,296),(0,350),(-90,296)]) if front else Polygon([(-90,258),(90,258),(90,338),(0,345),(-90,338)]))
    if front:take('chest',B(-90,90,90,186));take('abdomen',B(-90,186,90,262))
    else:take('back',B(-90,90,90,258))
    take('leg',B(-90,255,90,548))
    return z
def path(g):
    out=''
    for p in ([g] if g.geom_type=='Polygon' else [q for q in g.geoms if q.geom_type=='Polygon']):
        if p.area<2:continue
        p=p.simplify(.12)
        for r in [p.exterior]+[i for i in p.interiors if Polygon(i).area>1]:
            out+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(r.coords)[:-1])+'Z'
    return out
o={'front':{k:path(v) for k,v in cut(True).items()},'back':{k:path(v) for k,v in cut(False).items()}}
json.dump(o,open(Path(__file__).parent/'body.json','w'),separators=(',',':'))
