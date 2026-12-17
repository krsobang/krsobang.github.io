import json
from common import *
def dump(n,h,cam,o,lb): json.dump({"w":1600,"h":h,"style":"real","camera":cam,"room":ROOM,"objects":o,"dims":[],"labels":lb},open(n,'w'),ensure_ascii=False)
extra=[L("elight",[4.0,2.45,0]),L("ext",[4.12,0,.25])]
dump('fig1.json',950,{"pos":[5.6,2.15,6.6],"target":[3.45,1.1,.8],"fov":40},gen()+batt()+extra,[
 {"text":"자가발전설비 — 지진하중 계산(제3조의2②) + 앵커볼트(제3조의2③)","at":[1.75,.93,1.6],"dx":-40,"dy":-320,"style":"red"},
 {"text":"앵커볼트(위치·개수는 예)","at":bolt(2200),"dx":60,"dy":130,"style":"red"},
 {"text":"기초 패드 — 구조안전성 확인(제3조의2④)","at":[1.35,.08,2.18],"dx":40,"dy":110},
 {"text":"축전지설비(예) — 전도되지 않게(제17조제2호)","at":[5.5,2.1,.6],"dx":-10,"dy":-85,"style":"red"}])
RD='#e01010'; y=PH+.006
def rod(a,b): return {"type":"rod","from":a,"to":b,"dia":.01,"color":RD}
b1,b2=bolt(1230),bolt(2200); zz=b2[2]+.09
dims=[rod([b1[0],y,zz],[b2[0],y,zz]),rod([b2[0]+.06,y,b2[2]],[3.575,y,b2[2]])]
for x in (b1[0],b2[0]): dims+=[rod([x,y,zz-.035],[x,y,zz+.035])]
dims+=[rod([3.57,y,b2[2]-.05],[3.57,y,b2[2]+.05])]
dump('fig2.json',900,{"pos":[4.25,1.05,3.75],"target":[2.85,.33,1.75],"fov":36},gen()+dims,[
 {"text":"볼트 간격","at":[(b1[0]+b2[0])/2,y,zz],"dx":-60,"dy":150,"style":"red"},
 {"text":"모서리까지 거리","at":[3.4,y,b2[2]],"dx":130,"dy":-130,"style":"red"},
 {"text":"정착부(패드·바닥) 두께","at":[3.58,.07,2.0],"dx":110,"dy":90},
 {"text":"콘크리트 강도·균열 여부","at":[2.2,.08,2.18],"dx":-90,"dy":120},
 {"text":"발전기 받침 프레임(예)","at":[1.9,.24,1.9],"dx":-190,"dy":110}])
