import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def P(a,b,d=.114,c=None):
    o={"type":"pipe","from":a,"to":b,"dia":d}
    if c: o["color"]=c
    return o
def R(a,b,d=.025,c='steel'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
YEL='#d9a21b'; BLU='#2f6fc0'
TOP=3.0
def clamp_x(x,y,z,c): return P([x-.05,y,z],[x+.05,y,z],.17,c)
def clamp_z(x,y,z,c): return P([x,y,z-.05],[x,y,z+.05],.17,c)
def lat_x(x,y,z,s=1):   # 배관 x방향 진행, 횡방향(z) 버팀대
    h=TOP-y; return [clamp_x(x,y,z,YEL),R([x,y,z],[x,TOP,z+s*h],.035,YEL),B([x-.08,TOP-.03,z+s*h-.08],[x+.08,TOP,z+s*h+.08],YEL)]
def lon_x(x,y,z,s=1):   # 배관 x방향 진행, 종방향(x) 버팀대
    h=TOP-y; return [clamp_x(x,y,z,BLU),R([x,y,z],[x+s*h,TOP,z],.035,BLU),B([x+s*h-.08,TOP-.03,z-.08],[x+s*h+.08,TOP,z+.08],BLU)]
def hang(x,y,z): return [R([x,y,z],[x,TOP,z],.02)]
def dump(n,s): json.dump(s,open(n,'w'),ensure_ascii=False)
Y,Z=2.5,2.0
def run(x0,x1,lats,lons,hangs):
    o=[P([x0,Y,Z],[x1,Y,Z]),P([x0,Y,Z],[x0,1.2,Z]),P([x1,Y,Z],[x1,1.2,Z])]
    for x in lats:o+=lat_x(x,Y,Z)
    for x in lons:o+=lon_x(x,Y,Z)
    for x in hangs:o+=hang(x,Y,Z)
    return o
# fig1: 수평직선배관 14.8 m — 횡방향 2개 + 종방향 1개
room={"x":[0,16],"y":[0,TOP],"z":[0,4]}
o=run(0.6,15.4,[2.2,13.8],[8.0],[1.2,4.5,6.5,10.0,12.4,14.8])
dump('fig1.json',{"w":1600,"h":900,
 "title":"그림 1. 수평직선배관 하나 — 횡방향 버팀대 2개 이상 + 종방향 버팀대 1개 이상 (비축척 입체 개념도)",
 "note":"원문: 하나의 수평직선배관에 최소 횡방향 2개·종방향 1개(제9조제1항제6호), 횡방향 간격 12 m 이하·마지막 버팀대와 단부 1.8 m 이하(제10조제1항제3호·제4호), 종방향 간격 24 m 이하·단부 12 m 이하(제10조제2항제3호·제4호). 배관 길이·버팀대 위치·각도·행거 위치는 예시. AI 작성 비축척 — 생략: 보, 반자, 가지배관, 앵커 상세.",
 "camera":{"pos":[8.0,1.0,12.0],"target":[8.0,2.3,1.6],"fov":58},
 "room":room,"objects":o,
 "dims":[{"from":[0.6,1.9,2.0],"to":[2.2,1.9,2.0],"text":"1.6 m (1.8 m 이하)","dy":50},
         {"from":[2.2,1.9,2.0],"to":[13.8,1.9,2.0],"text":"11.6 m (12 m 이하)","dy":50},
         {"from":[13.8,1.9,2.0],"to":[15.4,1.9,2.0],"text":"1.6 m","dy":50}],
 "labels":[{"text":"횡방향 버팀대 (진행방향과 직각)","at":[2.2,2.8,2.3],"dx":-120,"dy":-90},
  {"text":"종방향 버팀대 (진행방향)","at":[8.25,2.75,2.0],"dx":40,"dy":-90,"style":"red"},
  {"text":"횡방향 버팀대","at":[13.8,2.8,2.3],"dx":60,"dy":-90},
  {"text":"배관 단부 (방향 전환)","at":[0.6,1.6,2.0],"dx":-40,"dy":110},
  {"text":"행거 (버팀대 아님)","at":[4.5,2.8,2.0],"dx":-60,"dy":120}]})
base=lambda objs,cam,rm=room:{"style":"real","camera":cam,"objects":objs,"dims":[],"labels":[],"room":rm}
r6={"x":[0,6],"y":[0,TOP],"z":[0,4]}
# p1 횡방향 확대
o=[P([0.5,Y,Z],[5.5,Y,Z])]+lat_x(3.0,Y,Z)+hang(1.2,Y,Z)+hang(4.8,Y,Z)
sp=base(o,{"pos":[5.2,1.7,4.6],"target":[2.8,2.5,2.2],"fov":42},r6)
sp["labels"]=[{"text":"배관 진행방향 →","at":[4.2,2.45,2.0],"dx":40,"dy":-60}]
dump('poster/p1.json',sp)
# p2 종방향 확대
o=[P([0.5,Y,Z],[5.5,Y,Z])]+lon_x(2.6,Y,Z)+hang(1.2,Y,Z)+hang(4.8,Y,Z)
sp=base(o,{"pos":[3.4,1.5,5.6],"target":[2.9,2.5,2.0],"fov":42},r6)
sp["labels"]=[{"text":"배관 진행방향 →","at":[4.2,2.35,2.0],"dx":-20,"dy":60}]
dump('poster/p2.json',sp)
# p3 횡방향 간격 (넓게)
sp=base(run(0.6,15.4,[2.2,13.8],[],[1.2,4.5,6.5,8.0,10.0,12.4,14.8]),{"pos":[9.5,0.9,10.5],"target":[10.3,2.4,1.6],"fov":44})
sp["dims"]=[{"from":[0.6,2.0,2.0],"to":[2.2,2.0,2.0],"text":"1.8 m 이하","dy":40},{"from":[2.2,2.0,2.0],"to":[13.8,2.0,2.0],"text":"12 m 이하","dy":40}]
dump('poster/p3.json',sp)
# p4 종방향 간격 (넓게)
r26={"x":[0,27],"y":[0,TOP],"z":[0,4]}
sp=base(run(0.6,26.4,[],[1.6,25.6],[3,6,9,12,15,18,21,24]),{"pos":[17.5,0.9,16.5],"target":[19.5,2.4,1.6],"fov":44},r26)
sp["dims"]=[{"from":[1.6,2.0,2.0],"to":[25.6,2.0,2.0],"text":"24 m 이하","dy":40}]
dump('poster/p4.json',sp)
# p5 수직직선배관: 4방향(벽으로 수평 지지) 최상부 + 8 m 이하
rv={"x":[0,3],"y":[0,9.4],"z":[0,3],"ceiling":False}
x,z=0.7,0.7
o=[P([x,0.2,z],[x,8.9,z]),P([x,8.9,z],[2.6,8.9,z]),B([0,3.05,0],[3,3.25,3],'concrete'),B([0,6.2,0],[3,6.4,3],'concrete'),B([0,9.2,0],[3,9.4,3],'concrete')]
def four_v(y):
    return [P([x,y-.05,z],[x,y+.05,z],.17,YEL),R([x,y,z],[0,y+.5,z],.06,YEL),B([0,y+.42,z-.08],[.02,y+.58,z+.08],YEL),
            R([x,y,z],[x,y+.5,0],.06,YEL),B([x-.08,y+.42,0],[x+.08,y+.58,.02],YEL)]
o+=four_v(8.45)+four_v(0.75)
sp=base(o,{"pos":[4.6,4.3,7.0],"target":[0.6,4.5,0.6],"fov":72},rv)
sp["dims"]=[{"from":[x+.35,0.75,z],"to":[x+.35,8.45,z],"text":"8 m 이하","dx":30}]
sp["labels"]=[{"text":"최상부 4방향","at":[x,8.45,z],"dx":70,"dy":40},{"text":"4방향 버팀대","at":[x,0.75,z],"dx":80,"dy":-30}]
dump('poster/p5.json',sp)
# p6 방향전환 600 mm 이내 겸용
o=[P([0.4,Y,1.0],[4.0,Y,1.0]),P([4.0,Y,1.0],[4.0,Y,3.8])]+lat_x(3.6,Y,1.0)+hang(1.4,Y,1.0)+hang(4.0,Y,3.0)
sp=base(o,{"pos":[6.4,1.5,5.2],"target":[3.4,2.5,1.8],"fov":44},r6)
sp["dims"]=[{"from":[3.6,2.25,1.0],"to":[4.0,2.25,1.0],"text":"600 mm 이내","dy":40}]
dump('poster/p6.json',sp)
Pst={"w":1200,"title":"흔들림 방지 버팀대,","highlight":"횡·종방향 간격부터","subtitle":"횡방향 12 m · 종방향 24 m · 수직 8 m — 단부 거리도 같이 봅니다",
"badge":"소방시설의 내진설계 기준 제3조제26호~제28호 · 제9조 · 제10조 · 제11조 · 소방청고시 제2026-1호(2026. 3. 1. 시행)",
"rows":[
 {"h":320,"panels":[
   {"n":1,"title":"횡방향 버팀대","span":6,"scene":"p1.json","callout_pos":"overlay",
    "callouts":[{"label":"진행방향과 직각 하중","value":"좌우 6 m 포함 12 m"}]},
   {"n":2,"title":"종방향 버팀대","span":6,"scene":"p2.json","callout_pos":"overlay",
    "callouts":[{"label":"진행방향 하중","value":"좌우 12 m 포함 24 m"}]}]},
 {"h":330,"panels":[{"n":3,"title":"횡방향 — 간격과 단부","span":12,"scene":"p3.json","callout_w":360,"callout_top":30,
   "callouts":[{"label":"중심선 기준 최대간격","value":"12 m 이하"},{"label":"마지막 버팀대 ~ 배관 단부","value":"1.8 m 이하"}]}]},
 {"h":300,"panels":[{"n":4,"title":"종방향 — 간격과 단부","span":12,"scene":"p4.json","callout_w":360,"callout_top":30,
   "callouts":[{"label":"수평주행·교차배관 간격","value":"24 m 이하"},{"label":"마지막 버팀대 ~ 배관 단부","value":"12 m 이하"}]}]},
 {"h":380,"panels":[
   {"n":5,"title":"수직직선배관","span":6,"scene":"p5.json","callout_pos":"overlay",
    "callouts":[{"label":"길이 1 m 초과 최상부","value":"4방향 버팀대"},{"label":"4방향 버팀대 사이","value":"8 m 이하"}]},
   {"n":6,"title":"방향전환 600 mm","span":6,"scene":"p6.json","callout_pos":"overlay",
    "callouts":[{"label":"횡방향 버팀대를","value":"인접배관 종방향 겸용"}]}]}],
"footer":"AI(Claude) 작성 비축척 3D 개념도 · 노란색 = 횡방향(또는 4방향), 파란색 = 종방향 · 패널마다 해당 버팀대만 표시 · 수치는 국가법령정보센터 원문(2026. 12. 3. 확인)에 있는 것만 · 소방 실무 기준 노트"}
json.dump(Pst,open('poster/poster.json','w'),ensure_ascii=False,indent=1)
