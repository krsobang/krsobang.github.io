import json
from common import *
ROOM={"x":[0,6.6],"y":[0,2.9],"z":[0,4.4]}
o=pad(.7,3.9,.75,2.25)+genset(1.0,1.5)+genanchors(1.0,1.5)
o+=pad(4.55,5.75,.1,.9,.1)+cabinet(4.8,.48)+cabanchor(4.8,.48)
o+=[{"type":"emergency_light","pos":[4.25,2.35,0]},{"type":"sign","pos":[2.9,2.0,0],"w":.0001,"h":.0001,"text":""}]
o=[q for q in o if q.get('type')!='sign']
spec={"w":1600,"h":1000,"style":"real","camera":{"pos":[5.7,2.5,5.3],"target":[3.15,.85,1.0],"fov":45},"room":ROOM,"objects":o,"dims":[],
"labels":[
 {"text":"자가발전설비 — 지진하중 계산(제3조의2②) + 앵커볼트(제3조의2③)","at":[2.0,1.2,1.7],"dx":-60,"dy":-210,"style":"red"},
 {"text":"앵커볼트(위치·개수는 예)","at":[3.46,.2,2.08],"dx":30,"dy":110,"style":"red"},
 {"text":"기초 패드 — 구조안전성 확인(제3조의2④)","at":[1.6,.08,2.25],"dx":-60,"dy":95},
 {"text":"축전지설비(예) — 전도되지 않게(제17조제2호)","at":[5.15,1.85,.6],"dx":30,"dy":-95,"style":"red"}]}
json.dump(spec,open('fig1.json','w'),ensure_ascii=False)
# fig2: 앵커 부위 확대 — 빨간 선은 바닥에 그은 치수선(볼트 간격 / 모서리까지 거리)
o=pad(.7,3.9,.75,2.25)+genset(1.0,1.5)+genanchors(1.0,1.5)
RD='#e01010'; y=.16
o+=[R([2.345,y,2.19],[3.465,y,2.19],.012,RD),R([3.465,y,2.08],[3.9,y,2.08],.012,RD)]
for xx,za,zb in ((2.345,2.14,2.23),(3.465,2.14,2.23),(3.89,2.03,2.13)): o+=[R([xx,y,za],[xx,y,zb],.012,RD)]
spec={"w":1600,"h":900,"style":"real","camera":{"pos":[4.75,.95,3.45],"target":[3.2,.32,1.75],"fov":40},"room":ROOM,"objects":o,"dims":[],
"labels":[
 {"text":"볼트 간격","at":[2.95,.16,2.19],"dx":-60,"dy":150,"style":"red"},
 {"text":"모서리까지 거리","at":[3.72,.16,2.08],"dx":190,"dy":-110,"style":"red"},
 {"text":"정착부(패드·바닥) 두께","at":[3.9,.07,2.1],"dx":110,"dy":40},
 {"text":"콘크리트 강도·균열 여부","at":[1.9,.08,2.25],"dx":-70,"dy":130},
 {"text":"발전기 받침 프레임(예)","at":[2.0,.24,1.97],"dx":-260,"dy":60}]}
json.dump(spec,open('fig2.json','w'),ensure_ascii=False)
