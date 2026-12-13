import json,sys
sys.path.insert(0,'..')
from common import *
def dump(n,objs,cam,room=None,labels=None):
    s={"style":"real","camera":cam,"objects":objs,"dims":[],"labels":labels or []}
    if room: s["room"]=room
    json.dump(s,open(n,'w'),ensure_ascii=False)
xs=[1.0+i*.33 for i in range(6)]; z=.3
def row(xs,z,anch=True):
    o=[]
    for x in xs: o+=cyl(x,z)
    o+=rack(xs[0],xs[-1],z,anchors=anch)
    # 집합관 + 연결관
    o+=[P([xs[0]-.2,1.95,z],[xs[-1]+.2,1.95,z],.1,'#7d858d')]
    for x in xs: o+=[R([x,1.79,z],[x,1.95,z],.03,'#b08a3c')]
    return o
# p1 저장용기실 전경
o=row(xs,z)
o+=[{"type":"control_panel","pos":[3.7,0.45,.12],"w":.55,"d":.2,"h":1.2}]+wallbolts(3.7,0.55,.55,1.2,0,.22)
o+=starter(4.5,.18)
dump('p1.json',o,{"pos":[5.6,2.3,4.6],"target":[2.6,1.0,.4],"fov":46},{"x":[0,6],"y":[0,3.0],"z":[0,4.5]})
# p2 전도 방지: 용기 3본 + 프레임
x3=[1.0,1.33,1.66]; o=[]
for x in x3: o+=cyl(x,.3)
o+=rack(x3[0],x3[-1],.3)
dump('p2.json',o,{"pos":[3.2,1.7,2.9],"target":[1.33,.9,.3],"fov":44},{"x":[0,3],"y":[0,2.6],"z":[0,3.5]})
# p3 지진하중 계산 → 앵커: 바닥 채널·앵커 근접
o=[]
for x in x3: o+=cyl(x,.3)
o+=rack(x3[0],x3[-1],.3)
dump('p3.json',o,{"pos":[3.3,1.5,3.2],"target":[1.25,.55,.3],"fov":44},{"x":[0,3],"y":[0,2.6],"z":[0,3.5]})
# p4 제어반등 → 제14조: 벽 고정 제어반, 볼트 4개
o=[{"type":"control_panel","pos":[1.3,0.45,.12],"w":.6,"d":.2,"h":1.2}]+wallbolts(1.3,0.55,.6,1.2,0,.22)
dump('p4.json',o,{"pos":[2.7,1.5,2.9],"target":[1.2,1.05,.15],"fov":44},{"x":[0,3],"y":[0,2.6],"z":[0,3]})
# p5 기동장치·비상전원: 기동용기 2개 + 축전지 상자
o=starter(1.0,.18)+starter(1.4,.18)
o+=[B([1.9,1.0,0],[2.35,1.45,.22],'#d9d4c4')]+wallbolts(2.125,0.95,.45,.5,0,.22)
dump('p5.json',o,{"pos":[3.3,1.6,2.6],"target":[1.6,.95,.15],"fov":44},{"x":[0,3.2],"y":[0,2.6],"z":[0,3]})
P={"w":1200,"title":"가스계 용기","highlight":"전도 방지","subtitle":"용기 고정·앵커 / 제어반 제14조 / 기동장치 오동작 X",
"badge":"소방시설의 내진설계 기준 제18조 · 제3조의2 · 제14조 · 소방청고시 제2026-1호(2026. 3. 1. 시행)",
"rows":[
 {"h":380,"panels":[{"n":1,"title":"대상 — 4가지 설비","span":12,"scene":"p1.json","callout_w":330,"callout_top":40,
   "callouts":[{"label":"제18조","value":"CO₂·할론·할로겐화합물 및 불활성기체·분말"},{"label":"","value":"저장용기 · 제어반등 · 기동장치 · 비상전원"}]}]},
 {"h":330,"panels":[
   {"n":2,"title":"저장용기 전도 방지","span":6,"scene":"p2.json","callout_pos":"overlay",
    "callouts":[{"label":"제18조제1항","value":"전도 X"}],
    "tags":[{"text":"고정 프레임(예)","x":0.18,"y":0.3}]},
   {"n":3,"title":"하중 계산 → 앵커","span":6,"scene":"p3.json","callout_pos":"overlay",
    "callouts":[{"label":"지진하중","value":"제3조의2제2항"},{"label":"앵커볼트","value":"제3조의2제3항"}]}]},
 {"h":330,"panels":[
   {"n":4,"title":"제어반등은 제14조","span":6,"scene":"p4.json","callout_pos":"overlay",
    "callouts":[{"label":"제18조제2항 → 제14조","value":"450 N 단서 포함"}]},
   {"n":5,"title":"기동장치·비상전원","span":6,"scene":"p5.json","callout_pos":"overlay",
    "callouts":[{"label":"제18조제3항","value":"오동작 X"}],
    "tags":[{"text":"기동용기(예)","x":0.25,"y":0.2},{"text":"축전지(예)","x":0.7,"y":0.25}]}]}],
"footer":"비축척 3D 개념도 · 조문·수치는 국가법령정보센터 원문(2026. 12. 14. 확인)만 · 프레임·브래킷 형상, 용기 수·색은 예시 · 생략: 분사헤드·선택밸브·배관 상세"}
json.dump(P,open('poster.json','w'),ensure_ascii=False,indent=1)
