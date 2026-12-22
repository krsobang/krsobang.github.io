"""유수검지장치(제15조)·버팀대 고정장치(제12조) 장면. fire_lib.js 필요"""
import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def P(a,b,d=.114,c=None):
    o={"type":"pipe","from":a,"to":b,"dia":d}
    if c: o["color"]=c
    return o
def R(a,b,d=.025,c='steel'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def L(key,pos,**k): return dict({"type":"lib","key":key,"pos":pos},**k)
def T(p,dirs,d=.114): return {"type":"tee","pos":p,"dirs":dirs,"dia":d}
def dump(n,s): json.dump(s,open(n,'w'),ensure_ascii=False)
YEL='#d9a21b'; ORG='#f08a1c'; DK='#3b4652'
TOP=3.0
# 지진분리이음(그루브형 유동식 예시): 주황 이음쇠로 표시
def sj(p,ax):
    x,y,z=p; h=.045
    d={'x':(h,0,0),'y':(0,h,0),'z':(0,0,h)}[ax]
    a=[p[i]-d[i] for i in range(3)]; b=[p[i]+d[i] for i in range(3)]
    q=[]
    for s in (-1,1):   # 체결 볼트
        off={'x':(0,s*.095,0),'y':(s*.095,0,0),'z':(0,s*.095,0)}[ax]
        c=[p[i]+off[i] for i in range(3)]
        q.append(R([c[0],c[1],c[2]-.045],[c[0],c[1],c[2]+.045],.022,'steel'))
        q.append(B([c[0]-.03,c[1]-.022,c[2]-.028],[c[0]+.03,c[1]+.022,c[2]+.028],ORG))
    return [P(a,b,.165,ORG)]+q
VX,VZ,VY=1.75,.55,1.15      # 유수검지장치 중심
RX=.6; BY=.62; HY=2.55      # 입상관, 분기 높이, 상부 수평배관
def valve_room(right=4.4):
    o=[P([RX,0,VZ],[RX,TOP,VZ],.14)]
    o+=[P([RX,BY,VZ],[VX,BY,VZ]),P([VX,BY,VZ],[VX,VY-.112,VZ]),P([VX,VY+.112,VZ],[VX,HY,VZ]),P([VX,HY,VZ],[right,HY,VZ])]
    o+=[P([RX-.0,BY,VZ],[RX+.12,BY,VZ],.15),P([RX,BY-.12,VZ],[RX,BY+.12,VZ],.175)]
    for p in ([VX,BY,VZ],[VX,HY,VZ]): o.append({"type":"sphere","pos":p,"r":.066})
    o.append(L("av",[VX,VY,VZ],sz="100A"))
    o.append(L("bfly",[RX+.78,BY,VZ],sz="100A",rot=[0,0,-1.5708])) if False else None
    return [q for q in o if q]
def brace(x,y,z,s=1,top=TOP,c=YEL):
    """배관 x방향, 횡방향(z) 버팀대: 클램프 + 지지대 + 구조물 쪽 고정장치 + 앵커볼트"""
    h=top-.09-y; zz=z+s*h
    o=[P([x-.045,y,z],[x+.045,y,z],.15,c),B([x-.02,y+.05,z-.02+s*.05],[x+.02,y+.12,z+.02+s*.09],c),
       R([x,y+.06,z+s*.06],[x,top-.09,zz],.042,'#c9a13a' if c==YEL else c),
       B([x-.035,top-.13,zz-.045],[x+.035,top-.012,zz+.045],DK),B([x-.1,top-.014,zz-.12],[x+.1,top,zz+.12],DK)]
    for k in (-1,1): o+=[R([x,top-.05,zz+k*.088],[x,top+.0,zz+k*.088],.022,'steel'),R([x,top-.034,zz+k*.088],[x,top-.014,zz+k*.088],.042,'#d8dde2')]
    return o
def hang(x,y,z,t=TOP): return [{"type":"hanger","pos":[x,y,z],"top":t,"dia":.114,"axis":"x"}]
room={"x":[0,5],"y":[0,TOP],"z":[0,3.4]}
J=sj([RX+.38,BY,VZ],'x')
full=valve_room()+J+sj([VX,HY-.3,VZ],'y')+brace(3.1,HY,VZ,1)+hang(2.4,HY,VZ)+hang(4.0,HY,VZ)
# fig1 유수검지장치 주위 배관
dump('fig1.json',{"style":"real","w":1600,"h":1000,
 "note":"비축척 개념도 — 배관 구경·높이·버팀대 위치는 예시. 생략: 입상관 지진분리이음·4방향 버팀대, 배수·시험배관, 개폐밸브, 출입문·표지, 벽 고정.",
 "camera":{"pos":[4.2,1.75,5.0],"target":[2.05,1.5,.4],"fov":44},"room":room,"objects":full,
 "dims":[{"from":[RX,BY-.22,VZ],"to":[RX+.38,BY-.22,VZ],"text":"0.6 m 이내","dy":34}],
 "labels":[{"text":"유수검지장치 (제15조)","at":[VX+.05,VY,VZ+.1],"dx":190,"dy":30,"style":"red"},
  {"text":"분기배관 지진분리이음 (제7조제2항제3호)","at":[RX+.38,BY,VZ+.08],"dx":250,"dy":70},
  {"text":"입상관","at":[RX,1.9,VZ],"dx":-90,"dy":-30,"style":"light"},
  {"text":"흔들림 방지 버팀대 (제9조·제10조)","at":[3.1,2.7,.78],"dx":170,"dy":110},
  {"text":"고정장치 (제12조)","at":[3.1,2.95,.95],"dx":150,"dy":-10,"style":"red"}]})
# fig2 버팀대 고정부 확대
r2={"x":[0,3],"y":[0,TOP],"z":[0,3]}
d2=[P([0,2.45,.9],[3,2.45,.9])]+brace(1.5,2.45,.9,1)+hang(.7,2.45,.9)+hang(2.5,2.45,.9)
cam2={"pos":[2.75,2.05,2.7],"target":[1.5,2.74,1.12],"fov":33}
dump('fig2.json',{"style":"real","w":1600,"h":1000,
 "note":"비축척 개념도 — 고정장치 모양은 대표 형상 예시, 앵커볼트 2개·각도도 예시. 볼트 규격·개수와 허용하중은 제조사 성능인증 자료와 계산으로 결정.",
 "camera":cam2,"room":r2,"objects":d2,"dims":[],
 "labels":[{"text":"건축 구조부재","at":[1.0,3.0,1.6],"dx":-60,"dy":-30,"style":"light"},
  {"text":"앵커볼트","at":[1.5,2.955,1.448],"dx":210,"dy":-50,"style":"red"},
  {"text":"구조물 쪽 고정장치","at":[1.53,2.93,1.36],"dx":240,"dy":70,"style":"red"},
  {"text":"버팀대 지지대","at":[1.5,2.7,1.13],"dx":-220,"dy":30},
  {"text":"배관 쪽 고정장치 (클램프)","at":[1.5,2.45,.97],"dx":120,"dy":150,"style":"red"}]})
# 패널
S=lambda o,cam,rm,lb=[],dm=[]:{"style":"real","camera":cam,"room":rm,"objects":o,"labels":lb,"dims":dm}
dump('poster/p1.json',S(full,{"pos":[3.3,1.55,3.0],"target":[1.85,1.12,.5],"fov":36},room,[{"text":"연결부위","at":[VX,VY+.115,VZ+.09],"dx":120,"dy":-70}]))
dump('poster/p2.json',S(full,{"pos":[2.0,1.35,2.9],"target":[1.15,.72,.5],"fov":40},room,[{"text":"지진분리이음","at":[RX+.38,BY,VZ+.08],"dx":60,"dy":-90}],[{"from":[RX,BY-.2,VZ],"to":[RX+.38,BY-.2,VZ],"text":"0.6 m 이내","dy":36}]))
dump('poster/p3.json',S(d2,{"pos":[3.3,1.9,3.4],"target":[1.4,2.68,1.05],"fov":36},r2,[{"text":"고정장치","at":[1.5,2.93,1.4],"dx":130,"dy":20,"style":"red"}]))
dump('poster/p4.json',S(d2,{"pos":[2.15,2.45,2.25],"target":[1.5,2.92,1.32],"fov":30},r2,[{"text":"앵커볼트","at":[1.5,2.955,1.448],"dx":120,"dy":40,"style":"red"}]))
P_={"w":1200,"title":"알람밸브·버팀대","highlight":"고정장치","subtitle":"조문은 한 줄씩, 확인할 것은 연결 조문에 있습니다",
"badge":"소방시설의 내진설계 기준 제12조 · 제15조 · 소방청고시 제2026-1호(2026. 3. 1. 시행)",
"rows":[{"h":400,"panels":[
 {"n":1,"title":"유수검지장치","span":6,"scene":"p1.json","callout_pos":"overlay","callouts":[{"label":"지진 발생 시","value":"기능 유지"},{"label":"연결부위","value":"파손 X"}]},
 {"n":2,"title":"분기배관 65 mm 이상","span":6,"scene":"p2.json","callout_pos":"overlay","callouts":[{"label":"제7조제2항제3호","value":"지진분리이음"}]}]},
 {"h":400,"panels":[
 {"n":3,"title":"버팀대 고정장치","span":6,"scene":"p3.json","callout_pos":"overlay","callouts":[{"label":"작용 수평지진하중","value":"≤ 허용하중"}]},
 {"n":4,"title":"버팀대 앵커볼트","span":6,"scene":"p4.json","callout_pos":"overlay","callouts":[{"label":"최대허용하중 (제3조의2)","value":"설계하중 × 0.43"}]}]}],
"footer":"비축척 3D 개념도 · 주황색 = 지진분리이음, 노란색 = 버팀대 · 고정장치 모양·위치는 예시 · 조문·수치는 국가법령정보센터 원문(2026. 12. 22. 확인)만 · 생략: 배수·시험배관, 개폐밸브"}
json.dump(P_,open('poster/poster.json','w'),ensure_ascii=False,indent=1)
