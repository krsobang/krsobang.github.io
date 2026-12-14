import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def R(a,b,d=.03,c='dark'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def P(a,b,d=.07): return {"type":"pipe","from":a,"to":b,"dia":d}
def dump(n,objs,cam,room=None,dims=None,labels=None,**kw):
    s={"style":"real","camera":cam,"objects":objs,"dims":dims or [],"labels":labels or []}
    if room: s["room"]=room
    s.update(kw); json.dump(s,open(n,'w'),ensure_ascii=False)
H=3.0; py=2.6; hy=2.8
def grid(xs,zs,s=2.2,x0=0.3,x1=None,z0=None):
    o=[]
    for z in zs:
        o.append(P([xs[0]-0.6,py,z],[xs[-1]+0.6,py,z],.05))
        for x in xs:
            o.append(R([x,py,z],[x,hy-0.30*s*0.4,z],.035,'brass'))
            o.append({"type":"head_upright","pos":[x,hy,z],"s":s})
            o.append({"type":"plane","min":[x-0.12,0.012,z-0.12],"max":[x+0.12,0.016,z+0.12],"color":"#e8473f","opacity":0.85})
    o.append(P([xs[0]-0.6,py,zs[0]-0.4],[xs[0]-0.6,py,zs[-1]+0.4],.09))
    return o
def cell(x,z,h,col='#ffe234',op=0.35):
    return {"type":"plane","min":[x-h,0.01,z-h],"max":[x+h,0.012,z+h],"color":col,"opacity":op}
# 수평거리 R인 정방형 배치 예시 간격 S=R*sqrt2 (개념)
# p1 기본 2.1 m
S=2.97/1.0; xs=[1.5,1.5+S,1.5+2*S]; zs=[1.5,1.5+S]
o=grid(xs,zs)+[cell(xs[1],zs[0],S/2)]
dump('p1.json',o,{"pos":[6.2,6.8,10.5],"target":[6.6,0.6,2.6],"fov":40},{"x":[0,9.5],"y":[0,H],"z":[0,6],"ceiling":False,"left":False},
     dims=[{"from":[xs[1],0.05,zs[0]],"to":[xs[1]+S/2,0.05,zs[0]+S/2],"text":"2.1 m 이하","dx":-90,"dy":50}],
     labels=[{"text":"헤드 바로 아래(바닥 투영)","at":[xs[1],0.05,zs[0]],"dx":-60,"dy":-70}])
# p2 무대부·특수가연물 1.7 m (적재물 예시)
S=2.40; xs=[1.4,1.4+S,1.4+2*S,1.4+3*S]; zs=[1.3,1.3+S]
o=grid(xs,zs,2.0)+[cell(xs[1],zs[0],S/2)]
for i,(x,z) in enumerate([(0.6,3.9),(1.9,3.9),(3.2,3.9),(4.5,3.9),(5.8,3.9)]):
    o.append(B([x,0,z],[x+1.1,1.1,z+1.0],'#b98b4e'));o.append(B([x,1.15,z],[x+1.1,1.9,z+1.0],'#c99a5a'))
dump('p2.json',o,{"pos":[6.6,6.8,10.8],"target":[7.2,0.6,2.8],"fov":42},{"x":[0,9.5],"y":[0,H],"z":[0,6],"ceiling":False,"left":False},
     dims=[{"from":[xs[1],0.05,zs[0]],"to":[xs[1]+S/2,0.05,zs[0]+S/2],"text":"1.7 m 이하","dx":-90,"dy":50}],
     labels=[])
# p3 내화구조 2.3 m
S=3.25; xs=[1.5,1.5+S,1.5+2*S]; zs=[1.5,1.5+S]
o=grid(xs,zs)+[cell(xs[1],zs[0],S/2)]
for x in (0.0,9.6):
    o.append(B([x,0,-0.0],[x+0.5,H,0.5],'concrete')); o.append(B([x,0,6.3],[x+0.5,H,6.8],'concrete'))
dump('p3.json',o,{"pos":[6.6,7.2,11.5],"target":[7.2,0.6,3.0],"fov":42},{"x":[0,10.1],"y":[0,H],"z":[0,6.8],"ceiling":False,"left":False},
     dims=[{"from":[xs[1],0.05,zs[0]],"to":[xs[1]+S/2,0.05,zs[0]+S/2],"text":"2.3 m 이하","dx":-90,"dy":50}],
     labels=[])
# p4 전기차 충전구역: 내화구조라도 2.3 m 제외 → 2.1 m, 조기반응형
S=2.97; xs=[1.5,1.5+S,1.5+2*S]; zs=[1.5,1.5+S]
o=grid(xs,zs)+[cell(xs[1],zs[0],S/2,'#2f8be6',0.25)]
for x in (0.8,3.6,6.4):
    o+= [B([x,0.15,3.2],[x+1.8,0.75,6.6],'#5b6b7d'),B([x+0.2,0.75,3.9],[x+1.6,1.25,5.7],'#3e4b5a')]
    o.append(B([x+0.7,0,6.75],[x+1.1,1.4,6.95],'#2c9a5b'))
o.append({"type":"sign","pos":[4.5,2.1,6.98],"w":2.4,"h":0.35,"text":"전기차 충전구역"})
dump('p4.json',o,{"pos":[6.2,6.8,11.0],"target":[6.8,0.6,3.2],"fov":42},{"x":[0,9.5],"y":[0,H],"z":[0,7],"ceiling":False,"left":False},
     dims=[{"from":[xs[1],0.05,zs[0]],"to":[xs[1]+S/2,0.05,zs[0]+S/2],"text":"2.1 m 이하","dx":-90,"dy":50}],
     labels=[])
P_={"w":1200,"title":"수평거리","highlight":"2.1·1.7·2.3 m","subtitle":"각 부분 → 하나의 헤드 · 2026. 3. 1.부터 전기차 충전구역은 2.3 m 제외",
"badge":"스프링클러설비의 화재안전기술기준(NFTC 103) 2.7.3 · 국립소방연구원공고 제2026-35호(2026. 7. 1. 시행)",
"rows":[
 {"h":360,"panels":[
  {"n":1,"title":"기본 (2.7.3 본문)","span":6,"scene":"p1.json","callout_pos":"right","callout_w":220,"callout_top":60,
   "callouts":[{"label":"각 부분 → 헤드 수평거리","value":"2.1 m 이하"},{"label":"예외: 성능 별도 인정 헤드","value":"수리계산"}]},
  {"n":2,"title":"무대부·특수가연물 (2.7.3.1)","span":6,"scene":"p2.json","callout_pos":"right","callout_w":220,"callout_top":60,
   "callouts":[{"label":"무대부·특수가연물 장소","value":"1.7 m 이하"},{"label":"화재예방법 시행령","value":"별표 2"}]}]},
 {"h":360,"panels":[
  {"n":3,"title":"내화구조 (2.7.3.2)","span":6,"scene":"p3.json","callout_pos":"right","callout_w":220,"callout_top":60,
   "callouts":[{"label":"내화구조 특정소방대상물","value":"2.3 m 이하"},{"label":"전기차 충전구역","value":"제외"}]},
  {"n":4,"title":"전기차 충전구역 (2.7.3.2·2.7.5)","span":6,"scene":"p4.json","callout_pos":"right","callout_w":220,"callout_top":60,
   "callouts":[{"label":"내화구조여도","value":"2.1 m 이하"},{"label":"헤드 종류(2.7.5(4))","value":"조기반응형"}]}]}],
"footer":"비축척 3D 개념도 · 헤드 간격·바닥 크기는 예시(정방형 배치 가정) · 조문·수치는 국가법령정보센터 원문(2026. 12. 15. 확인)만 · 생략: 보·행거·반자·감지기"}
json.dump(P_,open('poster.json','w'),ensure_ascii=False,indent=1)
