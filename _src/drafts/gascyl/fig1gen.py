import json
from common import *
xs=[0.9+i*.33 for i in range(5)]; z=.3; o=[]
for x in xs: o+=cyl(x,z)
o+=rack(xs[0],xs[-1],z)
o+=[P([xs[0]-.2,1.95,z],[xs[-1]+.2,1.95,z],.1,'#7d858d')]
for x in xs: o+=[R([x,1.79,z],[x,1.95,z],.03,'#b08a3c')]
o+=[{"type":"control_panel","pos":[3.6,0.45,.12],"w":.6,"d":.2,"h":1.2}]+wallbolts(3.6,0.55,.6,1.2,0,.22)
o+=starter(4.5,.18)+starter(4.85,.18)
o+=[B([2.65,1.15,0],[3.05,1.6,.2],'#d9d4c4')]+wallbolts(2.85,1.1,.4,.5,0,.2)
spec={"w":1600,"h":1000,"style":"real",
"camera":{"pos":[5.9,2.4,5.0],"target":[2.7,1.0,.4],"fov":46},
"room":{"x":[0,6],"y":[0,3.0],"z":[0,4.5]},"objects":o,"dims":[],
"labels":[
 {"text":"저장용기 — 전도 없게(제18조제1항)","at":[xs[2],1.6,z+.14],"dx":-60,"dy":-110,"style":"red"},
 {"text":"고정 프레임·바닥 앵커(예) — 지진하중 제3조의2②, 앵커 제3조의2③","at":[xs[-1]+.07,.12,z+.18],"dx":-40,"dy":110,"style":"red"},
 {"text":"제어반등 — 제14조(450 N 단서 포함)","at":[3.6,1.5,.34],"dx":60,"dy":-150},
 {"text":"기동용기·비상전원(예) — 오동작 없게(제18조제3항)","at":[4.68,1.1,.25],"dx":60,"dy":-40},
 {"text":"축전지(예)","at":[2.85,1.6,.2],"dx":-10,"dy":-60}]}
json.dump(spec,open('fig1.json','w'),ensure_ascii=False)
