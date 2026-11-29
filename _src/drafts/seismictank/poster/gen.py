import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def P(a,b,d=.14,c=None):
    o={"type":"pipe","from":a,"to":b,"dia":d}
    if c: o["color"]=c
    return o
def R(a,b,d=.03): return {"type":"rod","from":a,"to":b,"dia":d}
def dump(n,objs,cam,room=None,dims=None,labels=None):
    s={"style":"real","camera":cam,"objects":objs,"dims":dims or [],"labels":labels or []}
    if room: s["room"]=room
    json.dump(s,open(n,'w'),ensure_ascii=False)
CON='#a9a59c'
ROOM={"x":[0,6],"y":[0,3.2],"z":[0,5],"ceiling":False}
CAM={"pos":[7.2,3.0,7.4],"target":[2.4,1.0,2.2],"fov":42}
# 공통: 콘크리트 기초 패드 + 수조
def base(): return [B([0.6,0,0.6],[4.0,0.25,2.8],CON),{"type":"tank","pos":[0.8,0.25,0.8],"w":3.0,"d":1.8,"h":1.9}]
# p1 본체·기초·연결부
o=base()+[P([3.8,0.7,2.6],[3.8,0.7,4.6])]
lb=[{"text":"본체(패널·프레임)","at":[1.8,1.6,2.6],"dx":-120,"dy":-60,"style":"red"},
    {"text":"기초(패드)","at":[3.95,0.15,1.2],"dx":70,"dy":-40,"style":"red"},
    {"text":"연결부(배관)","at":[3.8,0.7,3.8],"dx":60,"dy":40,"style":"red"}]
dump('p1.json',o,CAM,ROOM,None,lb)
# p2 고정(앵커)
o=base()
for x in (0.75,1.8,2.85,3.85):
    for z in (0.7,2.7):
        o.append(B([x-.09,0.25,z-.09],[x+.09,0.29,z+.09],'#2d343b'))
        o.append(R([x,0.25,z],[x,0.5,z],.07))
lb=[{"text":"앵커볼트 고정","at":[3.85,0.42,2.7],"dx":70,"dy":40,"style":"red"},
    {"text":"구조부재와 연결된 패드","at":[2.6,0.12,2.8],"dx":40,"dy":-150}]
dump('p2.json',o,{"pos":[5.6,1.5,4.6],"target":[3.3,0.5,2.3],"fov":40},ROOM,None,lb)
# p3 가요성이음장치
o=base()+[P([3.8,0.6,2.6],[3.8,0.6,3.2]),
  {"type":"flex","pts":[[3.8,0.6,3.2],[3.8,0.66,3.4],[3.8,0.6,3.6],[3.8,0.66,3.8]],"dia":.2},
  P([3.8,0.6,3.8],[3.8,0.6,4.8])]
lb=[{"text":"가요성이음장치","at":[3.8,0.66,3.5],"dx":60,"dy":-60,"style":"red"},{"text":"소화수조","at":[1.8,2.0,1.8],"dx":-60,"dy":-40}]
dump('p3.json',o,CAM,ROOM,None,lb)
# p4 착공신고 전 상세도 → 감리 확인
o=base()+[{"type":"sign","pos":[1.6,2.75,0.02],"text":"상세도·성능사양","bg":"#ffffff","fg":"#1f3a5f","w":1.6,"h":0.42},
          {"type":"sign","pos":[3.5,2.75,0.02],"text":"구조검토서","bg":"#ffffff","fg":"#1f3a5f","w":1.4,"h":0.42}]
lb=[{"text":"설치 상태와 비교","at":[3.8,1.2,2.0],"dx":70,"dy":-20,"style":"red"}]
dump('p4.json',o,CAM,ROOM,None,lb)
PS={"w":1200,"title":"소화수조 내진,","highlight":"언제 무엇을","subtitle":"내진설계 기준 업무처리 가이드라인(2023. 6. 28.) · 현행 제4조·별표 2",
"badge":"소방청 소방분석제도과-6813(2023. 6. 28.) · 대조: 내진설계 기준 제2026-1호 · 소방시설법 시행규칙 제3조",
"rows":[
 {"h":330,"panels":[
  {"n":1,"title":"확인 범위","span":6,"scene":"p1.json","callout_pos":"overlay",
   "callouts":[{"label":"제4조제1호 · 별표 2","value":"본체·패드·연결부"}]},
  {"n":2,"title":"고정","span":6,"scene":"p2.json","callout_pos":"overlay",
   "callouts":[{"label":"제4조제2호","value":"구조부재·패드에 고정"}]}]},
 {"h":330,"panels":[
  {"n":3,"title":"배관 연결","span":6,"scene":"p3.json","callout_pos":"overlay",
   "callouts":[{"label":"제4조제3호","value":"가요성이음장치"}]},
  {"n":4,"title":"제출·확인 시점","span":6,"scene":"p4.json","callout_pos":"overlay",
   "callouts":[{"label":"가이드라인 ❷ (시행규칙 제3조②2)","value":"착공신고 전 상세도"}]}]}],
"footer":"AI(Claude) 작성 비축척 3D 개념도 · 문구는 소방청 공문·가이드라인 PDF와 국가법령정보센터 원문(2026. 11. 30. 확인)에 있는 것만 · 생략: 수조 내부, 밸브류, 앵커 규격·개수(구조검토 대상)"}
json.dump(PS,open('poster.json','w'),ensure_ascii=False,indent=1)
