"""내진설계 기준 제3조의2제2항·제6조제2항·제10조 — 수평지진하중(Fpw) 영향구역 장면"""
import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def P(a,b,d=.114,c=None):
    o={"type":"pipe","from":a,"to":b,"dia":d}
    if c: o["color"]=c
    return o
def R(a,b,d=.025,c='steel'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def PL(a,b,c,op=.22): return {"type":"plane","min":a,"max":b,"color":c,"opacity":op}
YEL='#d9a21b'; BLU='#2f6fc0'; GRY='#8d969e'
TOP=3.0; Y=2.5; Z=2.0
def clamp_x(x,y,z,c): return P([x-.05,y,z],[x+.05,y,z],.17,c)
def lat(x,y=Y,z=Z,s=1):
    h=TOP-y; return [clamp_x(x,y,z,YEL),R([x,y,z],[x,TOP,z+s*h],.035,YEL),B([x-.08,TOP-.03,z+s*h-.08],[x+.08,TOP,z+s*h+.08],YEL)]
def lon(x,y=Y,z=Z,s=1):
    h=TOP-y; return [clamp_x(x,y,z,BLU),R([x,y,z],[x+s*h,TOP,z],.035,BLU),B([x+s*h-.08,TOP-.03,z-.08],[x+s*h+.08,TOP,z+.08],BLU)]
def hang(x,y=Y,z=Z,d=.114): return [{"type":"hanger","pos":[x,y,z],"top":TOP,"dia":d,"axis":"x"}]
def branches(xs,c=None,zl=(0.3,3.7)):
    o=[]
    for x in xs:
        o.append(P([x,Y,zl[0]],[x,Y,zl[1]],.048,c)); o+= [{"type":"hanger","pos":[x,Y,zl[0]+.4],"top":TOP,"dia":.048,"axis":"z"},{"type":"hanger","pos":[x,Y,zl[1]-.4],"top":TOP,"dia":.048,"axis":"z"}]
    return o
def dump(n,s): json.dump(s,open(n,'w'),ensure_ascii=False)
base=lambda objs,cam,rm,lab=[],dims=[]:{"style":"real","camera":cam,"objects":objs,"dims":dims,"labels":lab,"room":rm}
# p1 가동중량 — 충수 배관(×1.15)
r1={"x":[0,8],"y":[0,TOP],"z":[0,4]}
o=[P([0.5,Y,Z],[7.5,Y,Z],.114),P([2.3,Y-.09,Z],[3.9,Y-.09,Z],.04,'#4a90d9')]+hang(1.4)+hang(4.6)+hang(6.6)
o+=[{"type":"coupling","pos":[3.0,Y,Z],"axis":"x","dia":.114}]
dump('poster/p1.json',base(o,{"pos":[5.6,1.7,4.6],"target":[3.4,2.45,2.0],"fov":40},r1,
 [{"text":"물이 찬 배관","at":[2.6,Y,Z],"dx":160,"dy":-90}]))
# p2 횡방향 — 좌우 6 m 포함 12 m (수평주행·교차·가지배관 포함)
r2={"x":[0,16],"y":[0,TOP],"z":[0,12]}
o=[P([1,Y,Z],[15,Y,Z])]+lat(8.0)+hang(3)+hang(5.5)+hang(10.5)+hang(13)+branches([3.0,5.4,7.0,9.4,11.0,13.4])
o+=[PL([2.0,2.2,0.2],[14.0,2.22,3.8],YEL,.45)]
dump('poster/p2.json',base(o,{"pos":[8.0,1.3,9.5],"target":[8.0,2.45,2.0],"fov":46},r2,
 [{"text":"횡방향 버팀대","at":[8.0,2.8,2.3],"dx":40,"dy":-70}],
 [{"from":[2.0,2.1,3.8],"to":[14.0,2.1,3.8],"text":"12 m (좌우 6 m)","dy":30}]))
# p3 종방향 — 좌우 12 m 포함 24 m, 가지배관 하중 제외
r3={"x":[0,27],"y":[0,TOP],"z":[0,14]}
o=[P([0.8,Y,Z],[26.2,Y,Z])]+lon(13.2)+[x for h in [3,6,9,16,19,22,25] for x in hang(h)]+branches([2.5,6.0,9.5,17.0,20.5,24.0],GRY)
o+=[PL([1.5,2.2,1.6],[25.5,2.22,2.4],BLU,.3)]
dump('poster/p3.json',base(o,{"pos":[13.5,1.4,12.5],"target":[13.5,2.45,2.0],"fov":44},r3,
 [{"text":"종방향 버팀대","at":[13.4,2.8,2.0],"dx":40,"dy":-70},{"text":"회색 가지배관 = 종방향 하중 제외","at":[9.5,Y,3.4],"dx":-160,"dy":70}],
 [{"from":[1.5,2.1,2.4],"to":[25.5,2.1,2.4],"text":"24 m (좌우 12 m)","dy":30}]))
# p4 버팀대 각도 — 수직으로부터 45°/60°
r4={"x":[0,4],"y":[0,TOP],"z":[0,4]}
y4=1.9; h=TOP-y4
o=[P([2.0,y4,0.3],[2.0,y4,3.7],.114),P([1.95,y4,2.0],[2.05,y4,2.0],.17,YEL),R([2.0,y4,2.0],[2.0+h,TOP,2.0],.035,YEL),B([2.0+h-.08,TOP-.03,1.92],[2.0+h+.08,TOP,2.08],YEL),
   R([2.0,y4+.12,2.0],[2.0,TOP-.02,2.0],.012,'#c62828')]
o+=[{"type":"hanger","pos":[2.0,y4,0.9],"top":TOP,"dia":.114,"axis":"z"},{"type":"hanger","pos":[2.0,y4,3.1],"top":TOP,"dia":.114,"axis":"z"}]
dump('poster/p4.json',base(o,{"pos":[2.6,1.8,6.3],"target":[2.45,2.35,2.0],"fov":38},r4,
 [{"text":"수직선","at":[2.0,2.6,2.0],"dx":-90,"dy":-10,"style":"red"},{"text":"버팀대 각도 45°","at":[2.55,2.45,2.0],"dx":80,"dy":40}]))
Pst={"w":1200,"title":"수평지진하중","highlight":"Cp × Wp","subtitle":"별표 1 지진계수 × 가동중량(충수 배관 × 1.15) — 횡방향 12 m · 종방향 24 m 영향구역",
"badge":"소방시설의 내진설계 기준 제3조제4호·제10호 · 제3조의2제2항 · 제6조제2항 · 제10조 · 별표 1·3 · 소방청고시 제2026-1호(2026. 3. 1. 시행)",
"rows":[
 {"h":300,"panels":[
   {"n":1,"title":"가동중량 Wp","span":6,"scene":"p1.json","callout_pos":"overlay",
    "callouts":[{"label":"용수가 충전된 배관 무게","value":"× 1.15"}]},
   {"n":2,"title":"지진계수 Cp (별표 1)","span":6,"scene":"p4.json","callout_pos":"overlay",
    "callouts":[{"label":"Ss 0.33 이하 ~ 1.00","value":"0.35 ~ 0.51"}]}]},
 {"h":330,"panels":[{"n":3,"title":"횡방향 버팀대 — 영향구역","span":12,"scene":"p2.json","callout_w":380,"callout_top":30,
   "callouts":[{"label":"설치 위치 좌우 6 m 포함","value":"12 m 이내"},{"label":"포함 하중","value":"주행·교차·가지배관"}]}]},
 {"h":330,"panels":[{"n":4,"title":"종방향 버팀대 — 영향구역","span":12,"scene":"p3.json","callout_w":380,"callout_top":30,
   "callouts":[{"label":"설치 위치 좌우 12 m 포함","value":"24 m 이내"},{"label":"가지배관 하중","value":"제외"}]}]}],
"footer":"비축척 3D 개념도 · 노란색 = 횡방향 버팀대·영향구역, 파란색 = 종방향, 회색 = 종방향 하중에서 빼는 가지배관 · 배관 길이·간격·각도는 예시 · 조문·수치는 국가법령정보센터 원문(2027. 1. 1. 확인)만 · 생략: 헤드, 보, 앵커 상세"}
json.dump(Pst,open('poster/poster.json','w'),ensure_ascii=False,indent=1)
