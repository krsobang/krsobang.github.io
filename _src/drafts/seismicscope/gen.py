"""내진설계 기준 제2조 적용범위 — 제외 배관(성능시험·배수·지중매설) 장면. fire_lib.js 필요"""
import json, os
os.makedirs('poster', exist_ok=True)
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def P(a,b,d=.089,c=None):
    o={"type":"pipe","from":a,"to":b,"dia":d}
    if c: o["color"]=c
    return o
def R(a,b,d=.025,c='steel'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def L(key,pos,**k): return dict({"type":"lib","key":key,"pos":pos},**k)
def T(p,dirs,d=.089,c=None):
    o={"type":"tee","pos":p,"dirs":dirs,"dia":d}
    if c: o["color"]=c
    return o
def E(p,dirs,d=.089,c=None):
    o={"type":"elbow","pos":p,"dirs":dirs,"dia":d}
    if c: o["color"]=c
    return o
def dump(n,s): json.dump(s,open(n,'w'),ensure_ascii=False)
YEL='#d9a21b'; DK='#3b4652'; GR='#8796a6'; SOIL='#8a6b4d'
TOP=3.2
def brace(x,y,z,s=1,top=TOP,c=YEL,d=.15):
    h=top-.09-y; zz=z+s*h
    o=[P([x-.045,y,z],[x+.045,y,z],d,c),B([x-.02,y+.05,z-.02+s*.05],[x+.02,y+.12,z+.02+s*.09],c),
       R([x,y+.06,z+s*.06],[x,top-.09,zz],.042,'#c9a13a'),
       B([x-.035,top-.13,zz-.045],[x+.035,top-.012,zz+.045],DK),B([x-.1,top-.014,zz-.12],[x+.1,top,zz+.12],DK)]
    return o
def hang(x,y,z,t=TOP,d=.114,ax='x'): return [{"type":"hanger","pos":[x,y,z],"top":t,"dia":d,"axis":ax}]

# ---- 펌프실: 펌프 pos (1.5, PAD, 1.2). 토출 플랜지 윗면 (x+0.59, y+0.633), 흡입 플랜지 (+z 방향, x+0.208, y+0.36)
PAD=.15; PX,PZ=1.5,1.2
DX=PX+.59; DY=PAD+.633          # 토출 입상
TY=1.0                          # 성능시험배관 분기 높이
HY=2.75                         # 상부 수평 주배관
def pump_room():
    o=[B([PX-.95,0,PZ-.42],[PX+1.0,PAD,PZ+.42],'concrete'),L("pumpM",[PX,PAD,PZ])]
    # 토출측 주배관(적용) — 빨강
    o+=[P([DX,DY,PZ],[DX,TY,PZ]),T([DX,TY,PZ],[[0,-1,0],[0,1,0],[1,0,0]]),P([DX,TY,PZ],[DX,1.17,PZ]),
        L("check",[DX,1.27,PZ],sz="80A"),P([DX,1.37,PZ],[DX,HY,PZ]),E([DX,HY,PZ],[[0,-1,0],[-1,0,0]],.114),
        P([DX,HY,PZ],[.0,HY,PZ],.114)]
    o+=brace(1.05,HY,PZ,1)+hang(.45,HY,PZ)+hang(1.6,HY,PZ)
    # 흡입배관(적용) — 흡입 플랜지에서 +z 후 바닥 아래(수조)로
    SX=PX+.208; SY=PAD+.36; SZ=PZ+.24
    o+=[P([SX,SY,SZ],[SX,SY,2.05],.114),E([SX,SY,2.05],[[0,0,-1],[0,-1,0]],.114),P([SX,SY,2.05],[SX,0,2.05],.114)]
    # 성능시험배관(제외) — 회색
    o+=[P([DX,TY,PZ],[4.9,TY,PZ],.076,GR),L("gate",[2.75,TY+.198,PZ],sz="65A"),L("flow",[3.55,TY+.053,PZ],sz="65A"),
        L("gate",[4.3,TY+.198,PZ],sz="65A"),E([4.9,TY,PZ],[[-1,0,0],[0,-1,0]],.076,GR),P([4.9,TY,PZ],[4.9,.32,PZ],.076,GR)]
    # 배수구(바닥 집수정)
    o+=[B([4.62,0,PZ-.28],[5.18,.02,PZ+.28],'#2f3a44'),B([4.68,0,PZ-.22],[5.12,.025,PZ+.22],'#56626d')]
    # 배수배관(제외) — 체크밸브 위 드레인 25A → 바닥 배수구
    o+=[T([DX,1.47,PZ],[[0,-1,0],[0,1,0],[0,0,1]]),P([DX,1.47,PZ],[DX,1.47,PZ+.55],.034,GR),
        E([DX,1.47,PZ+.55],[[0,0,-1],[0,-1,0]],.034,GR),P([DX,1.47,PZ+.55],[DX,.06,PZ+.55],.034,GR)]
    o+=[B([DX-.16,0,PZ+.42],[DX+.16,.02,PZ+.7],'#2f3a44')]
    return o
room={"x":[0,6],"y":[0,TOP],"z":[0,3.6]}
full=pump_room()
dump('fig1.json',{"style":"real","w":1600,"h":1000,
 "note":"비축척 개념도 — 빨간색 = 내진 기준 적용 배관, 회색 = 제2조제1항 단서 제외 배관(예시). 구경·높이·밸브 배치는 예시. 생략: 수조, 압력챔버, 순환배관, 물올림장치.",
 "camera":{"pos":[5.4,2.25,4.9],"target":[2.6,1.4,1.0],"fov":48},"room":room,"objects":full,"dims":[],
 "labels":[{"text":"가압송수장치 — 적용 (제5조)","at":[PX-.45,.5,PZ+.2],"dx":-150,"dy":-110},
  {"text":"토출측 주배관 — 적용","at":[DX,2.1,PZ],"dx":-200,"dy":-10},
  {"text":"흔들림 방지 버팀대","at":[1.05,2.95,1.6],"dx":-120,"dy":110},
  {"text":"성능시험배관 — 제외","at":[4.0,TY-.03,PZ],"dx":60,"dy":110,"style":"red"},
  {"text":"배수배관 — 제외","at":[DX,.6,PZ+.55],"dx":170,"dy":150,"style":"red"},
  {"text":"유량계","at":[3.55,TY+.17,PZ],"dx":-10,"dy":-90,"style":"light"}]})

# ---- 지중매설배관 장면: 바닥 아래 흙(단면)으로 들어가는 배관
def buried():
    o=[B([1.0,0,.4],[5.6,.55,1.19],SOIL),B([1.0,0,1.19],[5.6,.27,1.7],SOIL),B([1.0,.55,.4],[5.6,.58,1.19],'#6e8a52')]
    o+=[P([1.6,2.4,1.25],[1.6,.33,1.25],.114),E([1.6,.33,1.25],[[0,1,0],[1,0,0]],.114,GR),P([1.6,.33,1.25],[5.6,.33,1.25],.114,GR)]
    return o
r4={"x":[0,6],"y":[0,3],"z":[0,3]}
bur=buried()
dump('fig1b.json',{"style":"real","w":1600,"h":1000,"note":"비축척 개념도 — 흙은 앞면을 잘라 배관이 보이게 그린 단면 표현. 매설 깊이·구경은 예시. 생략: 되메우기 재료, 보호관, 외벽.",
 "camera":{"pos":[4.9,1.75,4.0],"target":[2.9,.6,1.1],"fov":42},"room":r4,"objects":bur,"dims":[],
 "labels":[{"text":"지상 노출 배관 — 적용","at":[1.6,1.6,1.25],"dx":120,"dy":-60},
  {"text":"지중매설배관 — 제외","at":[3.8,.36,1.31],"dx":60,"dy":120,"style":"red"},
  {"text":"흙 (단면)","at":[4.6,.45,1.1],"dx":60,"dy":-110,"style":"light"}]})

S=lambda o,cam,rm,lb=[],dm=[]:{"style":"real","camera":cam,"room":rm,"objects":o,"labels":lb,"dims":dm}
dump('poster/p1.json',S(full,{"pos":[4.0,2.0,3.9],"target":[1.5,1.55,1.0],"fov":50},room,[{"text":"토출측 주배관","at":[DX,2.0,PZ],"dx":110,"dy":30},{"text":"버팀대","at":[1.05,2.95,1.6],"dx":-40,"dy":90}]))
dump('poster/p2.json',S(full,{"pos":[4.4,1.55,2.75],"target":[3.6,1.05,1.2],"fov":40},room,[{"text":"성능시험배관","at":[3.2,TY+.05,PZ],"dx":-40,"dy":-70,"style":"red"}]))
dump('poster/p3.json',S(full,{"pos":[3.6,1.5,3.6],"target":[DX,.95,PZ+.4],"fov":40},room,[{"text":"배수배관","at":[DX,.7,PZ+.55],"dx":110,"dy":-30,"style":"red"}]))
dump('poster/p4.json',S(bur,{"pos":[4.2,1.6,3.3],"target":[3.0,.5,1.2],"fov":42},r4,[{"text":"지중매설배관","at":[3.6,.4,1.25],"dx":-30,"dy":-70,"style":"red"}]))
P_={"w":1200,"title":"내진 기준","highlight":"적용 범위","subtitle":"대상은 설비 3종, 성능시험·지중매설·배수배관 등은 제외",
"badge":"소방시설의 내진설계 기준 제2조 · 소방시설법 시행령 제8조 · 소방청고시 제2026-1호(2026. 3. 1. 시행)",
"rows":[{"h":400,"panels":[
 {"n":1,"title":"대상 설비","span":6,"scene":"p1.json","callout_pos":"overlay","callouts":[{"label":"옥내소화전·스프링클러·물분무등","value":"설비 3종"}]},
 {"n":2,"title":"제외 ① 성능시험배관","span":6,"scene":"p2.json","callout_pos":"overlay","callouts":[{"label":"제2조제1항 단서","value":"제외"}]}]},
 {"h":400,"panels":[
 {"n":3,"title":"제외 ② 배수배관","span":6,"scene":"p3.json","callout_pos":"overlay","callouts":[{"label":"2021. 2. 19. 명시","value":"제외"}]},
 {"n":4,"title":"제외 ③ 지중매설배관","span":6,"scene":"p4.json","callout_pos":"overlay","callouts":[{"label":"제2조제1항 단서","value":"제외"}]}]}],
"footer":"비축척 3D 개념도 · 빨간색 = 적용 배관, 회색 = 제외 배관(예시) · 조문은 국가법령정보센터 원문(2026. 12. 25. 확인)만 · 생략: 수조, 순환배관, 물올림장치"}
json.dump(P_,open('poster/poster.json','w'),ensure_ascii=False,indent=1)
