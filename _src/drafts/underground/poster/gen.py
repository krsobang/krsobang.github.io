import json
def B(a,b,c,**k): d={"type":"box","min":a,"max":b,"color":c}; d.update(k); return d
def R(a,b,d=.03,c='dark'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def P(a,b,d,c): return {"type":"pipe","from":a,"to":b,"dia":d,"color":c}
def dump(n,objs,cam,room=None,labels=None,dims=None):
    s={"style":"real","camera":cam,"objects":objs,"dims":dims or [],"labels":labels or []}
    if room: s["room"]=room
    json.dump(s,open(n,'w'),ensure_ascii=False)
def racks(x0,x1,z=0.15,ys=(0.55,1.0,1.45),wrap=None):
    o=[]
    for y in ys:
        o.append(B([x0,y,z],[x1,y+.04,z+.5],'#6b737c'))
        for k in range(4):
            zz=z+.08+k*.11
            o.append(P([x0,y+.08,zz],[x1,y+.08,zz],.08,'#1d1f22'))
        if wrap:
            for wx in wrap:
                o.append(B([wx,y+.02,z+.02],[wx+.5,y+.16,z+.48],'#d9822b'))
    for x in [x0+.2+i*1.5 for i in range(int((x1-x0)/1.5)+1)]:
        if x<x1: o.append(B([x,0,z+.5],[x+.06,1.75,z+.56],'#55606b'))
    return o
H=2.6
# p1: 환기구 양쪽 3 m 이상 살수구역, 헤드 간격
o=racks(0.3,11.7)
o.append(P([1.0,2.2,1.6],[11.0,2.2,1.6],.07,'red'))
for x in [3.0,5.0,7.0,9.0]:
    o.append(P([x,2.2,1.6],[x,2.3,1.6],.03,'red')); o.append({"type":"head_upright","pos":[x,2.6-.02,1.6],"s":2.6})
o.append(B([5.4,2.55,0.9],[6.6,2.6,2.0],'#2b3138'))
for k in range(6): o.append(R([5.45,2.54,1.0+k*.18],[6.55,2.54,1.0+k*.18],.02,'steel'))
for k in range(5): o.append(R([5.6,0.3+k*.45,1.95],[6.4,0.3+k*.45,1.95],.03,'steel'))
o.append(R([5.6,0,1.95],[5.6,2.55,1.95],.03,'steel')); o.append(R([6.4,0,1.95],[6.4,2.55,1.95],.03,'steel'))
o.append({"type":"plane","min":[3.0,0.02,0.7],"max":[9.0,0.04,2.35],"color":"#3aa0e2","opacity":.35})
lab=[{"text":"환기구·작업구","at":[6.0,2.5,1.4],"dx":-10,"dy":-30},{"text":"연소방지설비 헤드","at":[5.0,2.6,1.6],"dx":-30,"dy":60},{"text":"살수구역","at":[4.6,0.05,1.0],"dx":-60,"dy":-40,"style":"red"}]
dims=[{"from":[3.0,0.1,2.3],"to":[6.0,0.1,2.3],"text":"3 m 이상"},{"from":[6.0,0.1,2.3],"to":[9.0,0.1,2.3],"text":"3 m 이상"}]
dump('p1.json',o,{"pos":[8.2,1.6,6.4],"target":[8.4,1.2,1.0],"fov":70},{"x":[0,12],"y":[0,H],"z":[0,7.0],"safety_line":False},lab,dims)
# p2: 소방대원 출입 가능 환기구 크기
o=[B([0,0,0],[6,0.04,4],'#9aa3a8')]
o.append(B([1.0,0.04,1.4],[2.2,0.09,2.3],'#3b4652'))
for k in range(9): o.append(R([1.05+k*.13,0.1,1.45],[1.05+k*.13,0.1,2.25],.025,'#8b949c'))
o.append(P([4.0,0.04,1.85],[4.0,0.1,1.85],.8,'#3b4652'))
o.append(P([4.0,0.1,1.85],[4.0,0.11,1.85],.72,'#59636d'))
lab=[{"text":"출입 가능","at":[1.6,0.1,1.4],"dx":0,"dy":-60,"style":"red"},{"text":"0.9 m 미만: 출입 불가","at":[4.0,0.1,1.85],"dx":-20,"dy":70}]
dims=[{"from":[1.0,0.12,1.3],"to":[2.2,0.12,1.3],"text":"1.2 m 이상"},{"from":[2.3,0.12,1.4],"to":[2.3,0.12,2.3],"text":"0.9 m 이상","label_at":[2.5,0.12,2.1]}]
dump('p2.json',o,{"pos":[3.6,3.4,5.2],"target":[3.2,0,1.8],"fov":52},None,lab,dims)
# p3: 방화벽 — 건축물로부터 20 m 이내, 60분+ 방화문, 내화채움
o=racks(0.3,11.6,ys=(0.55,1.0,1.45))
o.append(B([5.0,0,0],[5.3,H,0.9],'#a9a196')); o.append(B([5.0,0,1.9],[5.3,H,2.4],'#a9a196')); o.append(B([5.0,2.1,0.9],[5.3,H,1.9],'#a9a196'))
o.append(B([5.02,0,0.92],[5.28,2.08,1.88],'#c0392b'))
o.append(R([5.0,1.0,1.75],[4.95,1.0,1.75],.05,'steel'))
for y in (0.55,1.0,1.45): o.append(B([4.98,y-.02,0.12],[5.32,y+.2,0.7],'#e07b39'))
o.append(B([11.7,0,0],[12,H,2.4],'#d8d2c4'))
lab=[{"text":"출입문 60분+·60분 방화문","at":[5.0,1.6,1.4],"dx":-40,"dy":-80,"style":"red"},{"text":"관통부 내화채움구조","at":[5.0,1.55,0.4],"dx":-10,"dy":-50}]
dims=[{"from":[5.3,0.05,4.5],"to":[11.7,0.05,4.5],"text":"건축물로부터 20 m 이내","label_at":[6.4,0.05,4.5]}]
dump('p3.json',o,{"pos":[2.6,1.8,6.4],"target":[9.6,1.0,0.6],"fov":62},{"x":[0,12],"y":[0,H],"z":[0,7.0],"safety_line":False},lab,dims)
# p4: 연소방지재
o=racks(0.3,7.7,wrap=[2.2,5.6])
lab=[{"text":"연소방지재","at":[2.45,0.7,0.6],"dx":-20,"dy":80,"style":"red"},{"text":"케이블·전선","at":[3.6,1.55,0.4],"dx":-30,"dy":-40}]
dims=[{"from":[2.45,1.9,0.7],"to":[5.85,1.9,0.7],"text":"간격 350 m 이하","label_at":[3.6,1.9,0.7]}]
dump('p4.json',o,{"pos":[6.2,1.6,3.4],"target":[5.0,1.0,0.4],"fov":60},{"x":[0,8],"y":[0,H],"z":[0,7.0],"safety_line":False},lab,dims)
PS={"w":1200,"title":"지하구 연소방지설비·방화벽,","highlight":"지침으로 보는 기준",
 "subtitle":"「지하구의 화재안전기준 개정에 따른 업무처리 지침」(2021. 12. 17.) → 현행 NFTC 605",
 "badge":"소방청 「화재안전기준 지침정리집」(2024. 12.) 지-1 · 지하구의 화재안전기술기준(NFTC 605) 국립소방연구원공고 제2026-39호",
 "rows":[
  {"h":360,"panels":[{"n":1,"title":"환기구마다 양쪽 살수구역","span":7,"scene":"p1.json","callout_w":230,"callout_top":60,"callouts":[{"label":"한쪽 방향","value":"3 m 이상"},{"label":"헤드 간 수평거리(전용·개방형)","value":"2 m · 1.5 m 이하"}]},
                     {"n":2,"title":"'출입 가능' 환기구","span":5,"scene":"p2.json","callout_w":210,"callout_top":60,"callouts":[{"label":"지침 해석(한 변×다른 변)","value":"0.9 m · 1.2 m 이상"}]}]},
  {"h":360,"panels":[{"n":3,"title":"방화벽 위치","span":6,"scene":"p3.json","callout_w":220,"callout_top":60,"callouts":[{"label":"분기 지선 20 m 이하","value":"방화벽 제외 가능"},{"label":"분기점에서","value":"20 m 이내 설치 가능"}]},
                     {"n":4,"title":"연소방지재 난연성능","span":6,"scene":"p4.json","callout_w":240,"callout_top":60,"callouts":[{"label":"KS C IEC","value":"60332-3-24 이상"},{"label":"기존 대상(충족 간주)","value":"IEEE-383 등"}]}]}],
 "footer":"AI(Claude) 작성 비축척 3D 개념도 · 문구·수치는 지침정리집 원본과 국가법령정보센터 NFTC 605 원문(2026. 12. 4. 확인)에 있는 것만 · 통합감시시설·송수구 등 생략 · 소방 실무 기준 노트"}
json.dump(PS,open('poster.json','w'),ensure_ascii=False,indent=1)
