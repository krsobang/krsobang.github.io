"""NFTC 103 2.5.12 시험장치 장면. fire_lib.js 필요(PC 자료실에서 받아 load_lib.py)"""
import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def P(a,b,d=.114,c=None):
    o={"type":"pipe","from":a,"to":b,"dia":d}
    if c: o["color"]=c
    return o
def R(a,b,d=.025,c='steel'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def L(key,pos,**k): return dict({"type":"lib","key":key,"pos":pos},**k)
def dump(n,s): json.dump(s,open(n,'w'),ensure_ascii=False)
TOP=3.0
GRN='#2f8f4e'; FUN='#9aa5ae'
# ── 습식 유수검지장치실 ──
RX,RZ=.8,.55          # 입상관 x,z
AVY=1.05              # 유수검지장치 중심 높이
TY=1.75               # 시험배관 분기 높이(2차 측)
TX=1.75               # 시험배관 끝 x
OY=1.18               # 오리피스 높이
FY=.98                # 물받이 통 윗면
DX=2.35               # 수직배수배관 x
def valve25(p):
    """25 mm 개폐밸브(볼밸브 대표 형상 예시 — 라이브러리에 25 mm 밸브 없음)"""
    x,y,z=p
    return [P([x,y-.05,z],[x,y+.05,z],.05,'brass'),{"type":"sphere","pos":[x,y,z],"r":.038,"color":"brass"},
            R([x,y,z],[x,y,z+.06],.014,'steel'),B([x-.012,y-.01,z+.055],[x+.012,y+.13,z+.075],'#c62f28')]
def test_set(tx=TX,ty=TY,oy=OY,fy=FY,z=RZ,rx=RX):
    d=.034  # 25 mm 시험배관(외경 예시)
    o=[P([rx,ty,z],[tx,ty,z],d,GRN),{"type":"sphere","pos":[tx,ty,z],"r":.024,"color":GRN},
       P([tx,ty,z],[tx,oy+.03,z],d,GRN),
       *valve25([tx,ty-.28,z]),
       # 오리피스(반사판·프레임을 뺀 헤드 몸체 예시)
       R([tx,oy+.03,z],[tx,oy-.02,z],.03,'brass'),R([tx,oy-.02,z],[tx,oy-.045,z],.018,'brass'),
       # 물받이 통(깔때기) + 배수관
       P([tx,fy-.12,z],[tx,fy,z],.2,FUN),P([tx,fy-.2,z],[tx,fy-.12,z],.09,FUN),
       P([tx,fy-.2,z],[tx,.45,z],.06,'#7d8790'),{"type":"sphere","pos":[tx,.45,z],"r":.034,"color":'#7d8790'},
       P([tx,.45,z],[DX,.45,z],.06,'#7d8790')]
    return o
def room_wet():
    o=[P([RX,0,RZ],[RX,AVY-.115,RZ],.114),P([RX,AVY+.115,RZ],[RX,2.75,RZ],.114),
       {"type":"sphere","pos":[RX,2.75,RZ],"r":.065},P([RX,2.75,RZ],[4.2,2.75,RZ],.114),
       L("av",[RX,AVY,RZ],sz="100A"),
       {"type":"sphere","pos":[RX,TY,RZ],"r":.066},
       P([DX,0,RZ],[DX,2.6,RZ],.06,'#7d8790'),
       {"type":"hanger","pos":[2.4,2.75,RZ],"top":TOP,"dia":.114,"axis":"x"},{"type":"hanger","pos":[3.8,2.75,RZ],"top":TOP,"dia":.114,"axis":"x"}]
    return o+test_set()
room={"x":[0,4.4],"y":[0,TOP],"z":[0,3.2]}
full=room_wet()
dump('fig1.json',{"style":"real","w":1600,"h":1050,
 "note":"비축척 개념도 — 배관 위치·높이·밸브 모양은 예시. 생략: 유수검지장치 배수밸브·압력계·압력스위치 배선, 개폐표시형밸브, 표지.",
 "camera":{"pos":[3.3,1.75,3.3],"target":[1.5,1.3,.5],"fov":40},"room":room,"objects":full,
 "dims":[],
 "labels":[{"text":"유수검지장치(습식)","at":[RX,AVY,RZ+.12],"dx":-170,"dy":60,"style":"red"},
  {"text":"2차 측 배관에 연결 (2.5.12.1)","at":[RX+.1,TY,RZ+.05],"dx":-120,"dy":-110},
  {"text":"시험장치 배관 25 mm 이상 (2.5.12.2)","at":[1.3,TY,RZ],"dx":120,"dy":-120,"style":"red"},
  {"text":"개폐밸브","at":[TX+.05,TY-.28,RZ],"dx":200,"dy":-40},
  {"text":"개방형헤드 또는 오리피스","at":[TX+.02,OY-.03,RZ],"dx":230,"dy":20,"style":"red"},
  {"text":"물받이 통 · 배수관 (2.5.12.3)","at":[TX+.1,FY-.06,RZ],"dx":220,"dy":90},
  {"text":"수직배수배관","at":[DX,1.9,RZ],"dx":150,"dy":-20,"style":"light"}]})
# ── 건식·지하주차장: 가장 먼 가지배관 끝 ──
PY=2.3; SL=3.0
def ceil_scene():
    o=[P([0,PY,.6],[4.3,PY,.6],.089)]
    bxs=[1.0,2.5,4.0]
    for x in bxs:
        o+=[{"type":"sphere","pos":[x,PY,.6],"r":.05},P([x,PY,.6],[x,PY,4.2],.042)]
        for z in (1.3,3.1,4.0) if x<4 else (1.3,3.1):
            o+=[R([x,PY,z],[x,PY+.06,z],.027,'brass'),L("headUp",[x,PY+.06,z],s=1.6)]
        o.append({"type":"hanger","pos":[x,PY,1.9],"top":SL,"dia":.042,"axis":"z"})
    o+=[{"type":"hanger","pos":[1.7,PY,.6],"top":SL,"dia":.089,"axis":"x"},{"type":"hanger","pos":[3.3,PY,.6],"top":SL,"dia":.089,"axis":"x"}]
    o.append({"type":"beam","min":[0,2.45,2.3],"max":[6,SL,2.7]})
    # 가장 먼 가지배관(x=4.0) 끝에서 시험장치
    tx,tz=4.0,4.2
    o+=[{"type":"sphere","pos":[tx,PY,tz],"r":.03,"color":GRN},P([tx,PY,tz],[tx,1.25,tz],.034,GRN)]
    o+=valve25([tx,1.55,tz])
    o+=[R([tx,1.25,tz],[tx,1.2,tz],.03,'brass'),R([tx,1.2,tz],[tx,1.175,tz],.018,'brass'),
        P([tx,.86,tz],[tx,.98,tz],.2,FUN),P([tx,.78,tz],[tx,.86,tz],.09,FUN),P([tx,0,tz],[tx,.78,tz],.06,'#7d8790')]
    return o
room2={"x":[0,6],"y":[0,SL],"z":[0,5],"ceiling":True}
c2=ceil_scene()
dump('fig2.json',{"style":"real","w":1600,"h":1050,
 "note":"비축척 개념도 — 건식설비·지하주차장(2.5.15 단서) 예시. 헤드 수·간격·배관 높이는 예시. 생략: 건식 유수검지장치·공기압축기, 감지기, 조명, 배수 기울기.",
 "camera":{"pos":[6.6,1.55,5.6],"target":[2.3,1.95,2.3],"fov":46},"room":room2,"objects":c2,"dims":[],
 "labels":[{"text":"교차배관 (유수검지장치에서 옴)","at":[0.6,PY,.6],"dx":30,"dy":-110,"style":"light"},
  {"text":"가장 먼 가지배관의 끝","at":[4.0,PY,4.15],"dx":-280,"dy":-90,"style":"red"},
  {"text":"시험장치 배관 25 mm 이상","at":[4.0,1.9,4.2],"dx":-300,"dy":0},
  {"text":"개폐밸브 완전 개방 → 1분 이내 방사","at":[4.03,1.55,4.25],"dx":-300,"dy":90,"style":"red"},
  {"text":"물받이 통 · 배수관","at":[4.05,.92,4.2],"dx":200,"dy":40}]})
S=lambda o,cam,rm,lb=[],dm=[]:{"style":"real","camera":cam,"room":rm,"objects":o,"labels":lb,"dims":dm}
dump('poster/p1.json',S(full,{"pos":[2.6,1.6,2.6],"target":[1.1,1.35,.5],"fov":40},room,[{"text":"2차 측","at":[RX+.05,TY,RZ+.05],"dx":-110,"dy":70}]))
dump('poster/p2.json',S(full,{"pos":[1.75,1.55,1.85],"target":[1.35,1.42,.5],"fov":40},room,[{"text":"개폐밸브","at":[TX-.02,TY-.28,RZ+.06],"dx":-190,"dy":-60},{"text":"오리피스","at":[TX,OY-.03,RZ+.03],"dx":90,"dy":10,"style":"red"}]))
dump('poster/p3.json',S(full,{"pos":[2.6,1.4,2.0],"target":[1.8,.85,.5],"fov":40},room,[{"text":"물받이 통","at":[TX,FY-.05,RZ+.1],"dx":-160,"dy":-30,"style":"red"},{"text":"배수관","at":[(TX+DX)/2,.45,RZ+.03],"dx":90,"dy":-80}]))
dump('poster/p4.json',S(c2,{"pos":[5.3,1.5,6.3],"target":[3.2,1.85,3.3],"fov":44},room2,[]))
P_={"w":1200,"title":"시험장치,","highlight":"어디에 어떻게?","subtitle":"유수검지장치가 제대로 작동하는지 물을 흘려 시험하는 배관입니다",
"badge":"스프링클러설비의 화재안전기술기준(NFTC 103) 2.5.12 · 2.5.15 · 국립소방연구원공고 제2026-35호(2026. 7. 1. 시행)",
"rows":[{"h":400,"panels":[
 {"n":1,"title":"습식·부압식: 연결 위치","span":6,"scene":"p1.json","callout_pos":"overlay","callouts":[{"label":"2.5.12.1","value":"유수검지장치 2차 측 배관"}]},
 {"n":2,"title":"배관 끝 구성","span":6,"scene":"p2.json","callout_pos":"overlay","callouts":[{"label":"구경 (2.5.12.2)","value":"25 mm 이상"},{"label":"끝 (2.5.12.2)","value":"개폐밸브 + 오리피스"}]}]},
 {"h":400,"panels":[
 {"n":3,"title":"방사된 물 처리","span":6,"scene":"p3.json","callout_pos":"overlay","callouts":[{"label":"2.5.12.3","value":"물받이 통 + 배수관"}]},
 {"n":4,"title":"건식 · 지하주차장 단서","span":6,"scene":"p4.json","callout_pos":"overlay","callouts":[{"label":"연결","value":"가장 먼 가지배관 끝"},{"label":"건식 2,840 L 초과 · 2.5.15","value":"1분 이내 방사"}]}]}],
"footer":"비축척 3D 개념도 · 초록색 = 시험장치 배관 · 밸브·물받이 통 모양과 높이는 예시 · 조문·수치는 국가법령정보센터 원문(2026. 12. 23. 확인)만 · 생략: 유수검지장치 배수밸브·압력스위치, 감지기"}
json.dump(P_,open('poster/poster.json','w'),ensure_ascii=False,indent=1)
