import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def R(a,b,d=.03,c='dark'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def P(a,b,d=.07): return {"type":"pipe","from":a,"to":b,"dia":d}
def V(x,y,z,s=1.0,plate=None):
    o={"type":"alarm_valve","pos":[x,y,z],"s":s}
    if plate is not None: o["plate"]=plate
    return o
def dump(n,objs,cam,room=None,dims=None,labels=None,**kw):
    s={"style":"real","camera":cam,"objects":objs,"dims":dims or [],"labels":labels or []}
    if room: s["room"]=room
    s.update(kw); json.dump(s,open(n,'w'),ensure_ascii=False)
def head(x,y,z,s=2.4,pipe_y=None):
    o=[]
    if pipe_y is not None: o.append(R([x,pipe_y,z],[x,y-0.30*s*0.4,z],.035,'brass'))
    o.append({"type":"head_upright","pos":[x,y,z],"s":s}); return o
H=3.0; py=2.6; hy=2.8
# p1 방호구역 면적
o=[{"type":"plane","min":[0.3,0.01,0.3],"max":[9.7,0.012,7.7],"color":"#ffe234","opacity":0.28}]
for z in (1.3,3.3,5.3,7.0):
    o.append(P([0.3,py,z],[9.7,py,z],.06))
    for x in (1.2,3.2,5.2,7.2,9.2): o+=head(x,hy,z,2.2,py)
o.append(P([0.3,py,1.0],[0.3,py,7.3],.1))
for x in (2.2,6.2): o.append(R([x,py,3.3],[x,H,3.3],.02))
dump('p1.json',o,{"pos":[5,9.5,15.5],"target":[5,0.5,4.0],"fov":42},{"x":[0,10],"y":[0,H],"z":[0,8],"ceiling":False,"left":False},
     labels=[{"text":"하나의 방호구역(비축척)","at":[7.5,0.05,4.3],"dx":40,"dy":30}])
# p2 1구역 1개 이상
o=[{"type":"plane","min":[1.4,0.01,0.2],"max":[5.4,0.012,6],"color":"#2f8be6","opacity":0.22},
   {"type":"plane","min":[5.6,0.01,0.2],"max":[9.6,0.012,6],"color":"#ffe234","opacity":0.28}]
for i,(vx,x0,x1) in enumerate([(0.45,1.6,5.2),(1.45,5.8,9.4)]):
    o.append(P([vx,0.3,0.35],[vx,0.9,0.35],.1)); o.append(V(vx,1.15,0.35,1.5,False)); o.append(P([vx,1.4,0.35],[vx,py-0.12*i,0.35],.1))
    yy=py-0.12*i; zz=1.6+2.0*i
    o.append(P([vx,yy,0.35],[vx,yy,zz],.09)); o.append(P([vx,yy,zz],[x1,yy,zz],.08))
    o.append(P([x0,yy,zz],[x0,yy,zz],.08))
    for z in (zz-1.2,zz+1.2,zz+2.6):
        if 0.4<z<5.8: o.append(P([x0,yy,z],[x1,yy,z],.05))
    o.append(P([(x0+x1)/2,yy,max(0.4,zz-1.2)],[(x0+x1)/2,yy,min(5.6,zz+2.6)],.07))
    for x in (x0+0.4,(x0+x1)/2+0.6,x1-0.4):
        for z in (zz-1.2,zz,zz+1.2,zz+2.6):
            if 0.4<z<5.8: o+=head(x,hy,z,1.9,yy)
o.append(P([0.2,0.3,0.35],[1.7,0.3,0.35],.12))
dump('p2.json',o,{"pos":[6.0,5.2,10.0],"target":[3.6,1.0,2.2],"fov":46},{"x":[0,10],"y":[0,H],"z":[0,6],"ceiling":False},
     labels=[{"text":"방호구역 A","at":[3.4,0.05,4.6],"dx":0,"dy":0},{"text":"방호구역 B","at":[7.6,0.05,4.6],"dx":0,"dy":0},
             {"text":"유수검지장치 2개","at":[0.75,1.2,0.35],"dx":70,"dy":-60}])
# p3 2개 층
o=[B([0,3.0,0],[8,3.25,4],'concrete')]
for f,(y0,col) in enumerate([(0,'#2f8be6'),(3.25,'#ffe234')]):
    o.append({"type":"plane","min":[1.0,y0+0.012,0.2],"max":[7.8,y0+0.014,3.8],"color":col,"opacity":0.3})
    vy=y0+1.15; o.append(V(7.5,vy,1.0,1.0,False)); o.append(P([7.5,y0+0.02,1.0],[7.5,vy-0.25,1.0],.1))
    o.append(P([7.5,vy+0.25,1.0],[7.5,y0+2.55,1.0],.1)); o.append(P([0.4,y0+2.55,1.0],[7.5,y0+2.55,1.0],.08)); o.append(P([0.4,y0+2.55,2.8],[7.5,y0+2.55,2.8],.08)); o.append(P([7.5,y0+2.55,1.0],[7.5,y0+2.55,2.8],.08))
    for x in (1.8,3.8,5.8):
        for z in (1.0,2.8): o+=head(x,y0+2.76,z,1.9,y0+2.55)
dump('p3.json',o,{"pos":[4.2,4.4,11.5],"target":[4.0,3.1,1.8],"fov":46},{"x":[0,8],"y":[0,6.25],"z":[0,4],"ceiling":False},
     labels=[{"text":"2층 방호구역","at":[4.6,3.3,3.4],"dx":40,"dy":-25},{"text":"1층 방호구역","at":[5.6,0.05,3.0],"dx":0,"dy":0},{"text":"층마다 유수검지장치","at":[7.5,4.4,1.0],"dx":-110,"dy":-30}])
# p4 설치 위치·실
o=[{"type":"plane","min":[0.6,0.8,0.02],"max":[2.6,1.5,0.025],"color":"#ffe234","opacity":0.45},
   P([2.0,0.0,0.45],[2.0,0.85,0.45],.12), V(2.0,1.15,0.45,1.25,False), P([2.0,1.45,0.45],[2.0,H,0.45],.12),
   {"type":"cage","min":[0.7,0.0,0.05],"max":[2.5,2.1,1.25],"step":0.1},
   {"type":"door","pos":[1.08,0.15,1.26],"w":0.6,"h":1.2},
   {"type":"sign","pos":[1.08,1.55,1.27],"w":0.7,"h":0.18,"text":"유수검지장치실"}]
d=[{"from":[2.65,0,0.1],"to":[2.65,0.8,0.1],"text":"0.8 m 이상","dx":-10,"dy":40},
   {"from":[2.9,0,0.1],"to":[2.9,1.5,0.1],"text":"1.5 m 이하","dx":10,"dy":-40}]
dump('p4.json',o,{"pos":[2.2,1.5,5.6],"target":[0.9,1.05,0.5],"fov":44},{"x":[-1.6,4.2],"y":[0,H],"z":[0,3]},d,
     [{"text":"보호용 철망 구획","at":[2.5,2.0,1.25],"dx":40,"dy":-40}])
# p5 물은 유수검지장치를 지나 헤드로
o=[P([1.0,0.0,0.5],[1.0,0.9,0.5],.12),V(1.0,1.15,0.5,1.6),P([1.0,1.4,0.5],[1.0,py,0.5],.12),P([1.0,py,0.5],[6.5,py,0.5],.09)]
for x in (2.5,4.0,5.5): o+=head(x,hy,0.5,2.4,py)
dump('p5.json',o,{"pos":[4.2,1.6,6.0],"target":[3.2,1.5,0.5],"fov":46},{"x":[0,7],"y":[0,H],"z":[0,3],"left":False},
     labels=[{"text":"1차측(가압수)","at":[1.0,0.5,0.5],"dx":90,"dy":0},{"text":"2차측 → 헤드","at":[3.2,py,0.5],"dx":0,"dy":50}])
# p6 조기반응형 → 습식
o=[P([4.5,0.0,0.5],[4.5,0.9,0.5],.12),V(4.5,1.15,0.5,1.8,"습식"),P([4.5,1.4,0.5],[4.5,py,0.5],.12),P([0.3,py,0.5],[4.5,py,0.5],.09)]
for x in (0.9,2.4,3.6): o+=head(x,hy,0.5,2.4,py)
dump('p6.json',o,{"pos":[3.3,1.7,3.8],"target":[3.3,1.7,0.5],"fov":50},{"x":[0,7],"y":[0,H],"z":[0,3],"left":False},
     labels=[{"text":"조기반응형헤드","at":[2.4,2.45,0.5],"dx":-40,"dy":50}])
Pj={"w":1200,"title":"방호구역·유수검지장치","highlight":"기준","subtitle":"3,000 ㎡ 이하 · 구역마다 1개 이상 · 2개 층 금지 · 0.8~1.5 m",
"badge":"스프링클러설비의 화재안전기술기준(NFTC 103) 2.3.1 · 국립소방연구원공고 제2026-35호(2026. 7. 1. 시행)",
"rows":[
 {"h":350,"panels":[
  {"n":1,"title":"방호구역 면적 (2.3.1.1)","span":6,"scene":"p1.json","callout_pos":"overlay",
   "callouts":[{"label":"하나의 방호구역 바닥면적","value":"3,000 ㎡ 이하"},{"label":"격자형배관방식(수리계산)","value":"3,700 ㎡ 범위"}]},
  {"n":2,"title":"구역마다 유수검지장치 (2.3.1.2)","span":6,"scene":"p2.json","callout_pos":"overlay",
   "callouts":[{"label":"하나의 방호구역에","value":"1개 이상"}]}]},
 {"h":350,"panels":[
  {"n":3,"title":"층 기준 (2.3.1.3)","span":6,"scene":"p3.json","callout_pos":"overlay",
   "callouts":[{"label":"하나의 방호구역은","value":"2개 층 금지"},{"label":"층당 헤드 10개 이하·복층형 공동주택","value":"3개 층 이내"}]},
  {"n":4,"title":"설치 위치와 실 (2.3.1.4)","span":6,"scene":"p4.json","callout_pos":"overlay",
   "callouts":[{"label":"바닥으로부터","value":"0.8~1.5 m"},{"label":"개구부(출입문)","value":"0.5 × 1 m 이상"}]}]},
 {"h":330,"panels":[
  {"n":5,"title":"헤드 물은 장치를 지나서 (2.3.1.5)","span":6,"scene":"p5.json","callout_pos":"overlay",
   "callouts":[{"label":"단서: 송수구로 공급되는 물","value":"예외"}]},
  {"n":6,"title":"조기반응형헤드 (2.3.1.7)","span":6,"scene":"p6.json","callout_pos":"overlay",
   "callouts":[{"label":"유수검지장치 종류","value":"습식 또는 부압식"}]}]}],
"footer":"AI(Claude) 작성 비축척 3D 개념도 · 유수검지장치는 습식 알람밸브 형상으로 단순화 · 조문·수치는 국가법령정보센터 원문(2026. 12. 1. 확인) · 생략: 개폐표시형밸브·시험장치·배수설비·자연낙차(2.3.1.6)"}
json.dump(Pj,open('poster.json','w'),ensure_ascii=False,indent=1)
