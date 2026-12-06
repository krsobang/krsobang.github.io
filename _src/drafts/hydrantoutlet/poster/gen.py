import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def P(a,b,d=.07,c=None):
    o={"type":"pipe","from":a,"to":b,"dia":d}
    if c: o["color"]=c
    return o
def dump(n,objs,cam,room=None,dims=None,labels=None,**kw):
    s={"style":"real","camera":cam,"objects":objs,"dims":dims or [],"labels":labels or []}
    if room: s["room"]=room
    s.update(kw); json.dump(s,open(n,'w'),ensure_ascii=False)
def cabinet(x,y0=0.45,w=0.9,h=1.25,d=0.22,valve_y=1.15,reel=False):
    """문을 연 옥내소화전 함(개념): 뒤판·옆판·바닥판 + 앵글밸브(방수구) + 호스"""
    o=[B([x-w/2,y0,0],[x+w/2,y0+h,0.02],'#c62f28'),
       B([x-w/2,y0,0],[x-w/2+0.02,y0+h,d],'#c62f28'),B([x+w/2-0.02,y0,0],[x+w/2,y0+h,d],'#c62f28'),
       B([x-w/2,y0,0],[x+w/2,y0+0.02,d],'#c62f28'),B([x-w/2,y0+h-0.02,0],[x+w/2,y0+h,d],'#c62f28'),
       # 문(열림, 옆으로 90도)
       B([x+w/2,y0,d],[x+w/2+0.02,y0+h,d+w*0.95],'#d8392f'),
       # 위치표시등
       {"type":"lamp","pos":[x-0.15,y0+h+0.02,0.02],"s":1.3},{"type":"lamp","pos":[x+0.15,y0+h+0.02,0.02],"s":1.3}]
    vx=x-w/2+0.2
    o+= [P([vx,0.0,0.06],[vx,valve_y,0.06],.07,'#c62f28'),            # 입상관(함 뒤 배관, 개념)
         P([vx,valve_y,0.06],[vx,valve_y,0.17],.065,'brass'),          # 방수구(앵글밸브 토출부)
         {"type":"sphere","pos":[vx,valve_y,0.06],"r":0.06,"color":"brass"},
         P([vx,valve_y+0.06,0.06],[vx,valve_y+0.16,0.06],.02,'steel'),
         P([vx-0.07,valve_y+0.16,0.06],[vx+0.07,valve_y+0.16,0.06],.025,'#c62f28')]  # 핸들
    hx=x+0.12
    if reel:
        o+=[P([hx,valve_y-0.25,0.03],[hx,valve_y-0.25,0.2],.5,'#3a3f45'),P([hx,valve_y-0.25,0.05],[hx,valve_y-0.25,0.18],.36,'#e9e2cf')]
    else:
        for i,dz in enumerate((0.04,0.09,0.14)):
            o.append(P([hx,valve_y-0.3,dz],[hx,valve_y-0.3,dz+0.045],.5-0.02*i,'#efe9d6'))
        o.append(P([hx,valve_y-0.3,0.185],[hx,valve_y-0.3,0.19],.2,'#8a8170'))
        o.append(P([hx+0.28,valve_y-0.55,0.06],[hx+0.28,valve_y-0.15,0.06],.04,'steel'))  # 관창
    return o,vx
H=2.8
# p1 층마다, 수평거리 25 m
o=[{"type":"plane","min":[0.2,0.01,0.2],"max":[13.8,0.012,7.8],"color":"#ffe234","opacity":0.25},
   {"type":"hydrant_box","pos":[1.2,0.6,0],"s":1.2}]
dump('p1.json',o,{"pos":[7.5,7.5,15.5],"target":[7,0.6,3.6],"fov":42},{"x":[0,14],"y":[0,H],"z":[0,8],"ceiling":False,"left":False},
     dims=[{"from":[1.2,0.05,0.4],"to":[13.6,0.05,7.6],"text":"수평거리 25 m 이하(비축척)","dx":30,"dy":-30}],
     labels=[{"text":"옥내소화전 함·방수구","at":[1.2,1.7,0.1],"dx":60,"dy":-30}])
# p2 높이 1.5 m 이하
o,vx=cabinet(1.6,valve_y=1.15)
o.insert(0,{"type":"plane","min":[0.3,0.0,0.005],"max":[2.9,1.5,0.008],"color":"#ffe234","opacity":0.35})
dump('p2.json',o,{"pos":[2.9,1.35,4.0],"target":[1.5,1.0,0.3],"fov":44},{"x":[-1.5,4.5],"y":[0,H],"z":[0,3.5]},
     dims=[{"from":[0.6,0,0.25],"to":[0.6,1.5,0.25],"text":"1.5 m 이하","dx":-60,"dy":0}],
     labels=[{"text":"방수구(앵글밸브)","at":[vx,1.15,0.17],"dx":-120,"dy":-70}])
# p3 호스 구경
o1,v1=cabinet(0.9,valve_y=1.15)
o2,v2=cabinet(3.1,valve_y=1.15,reel=True)
dump('p3.json',o1+o2,{"pos":[2.0,1.3,5.0],"target":[3.5,0.95,0.3],"fov":50},{"x":[-1,5.5],"y":[0,H],"z":[0,3.5]},
     labels=[{"text":"옥내소화전 호스 40 ㎜ 이상","at":[1.02,0.85,0.19],"dx":70,"dy":110},{"text":"호스릴 25 ㎜ 이상","at":[3.22,0.9,0.2],"dx":40,"dy":60}])
# p4 복층형 공동주택
o=[B([0,2.9,0],[4.15,3.15,5],'concrete'),B([4.15,2.9,0],[10,3.15,3.5],'concrete'),B([8.0,2.9,3.5],[10,3.15,5],'concrete'),B([4.15,2.9,3.5],[5.0,3.15,5],'concrete'),B([0,6.05,0],[10,6.3,5],'concrete'),
   B([4.0,0,0],[4.15,6.05,5],'#e9e3d6'),   # 공용복도/세대 경계벽
   {"type":"plane","min":[0.2,0.01,0.2],"max":[3.9,0.012,4.8],"color":"#2f8be6","opacity":0.25},
   {"type":"door","pos":[3.95,0,2.5],"w":0.9,"h":2.1}]
o[-1]={"type":"box","min":[4.0,0.0,2.0],"max":[4.16,2.1,2.9],"color":"door"}
o+= [{"type":"hydrant_box","pos":[1.2,0.55,0],"s":1.0}]
# 세대 내부 계단(개념)
for i in range(9):
    o.append(B([5.0+i*0.32,0,3.6],[5.32+i*0.32,0.32*(i+1),4.8],'#cfc6b4'))
dump('p4.json',o,{"pos":[5.2,4.0,14.5],"target":[5.0,2.9,2.0],"fov":44},{"x":[0,10],"y":[0,6.3],"z":[0,5],"ceiling":False},
     labels=[{"text":"출입구 층(복도): 방수구","at":[1.2,1.4,0.1],"dx":-20,"dy":-45},
             {"text":"출입구 없는 위층: 설치 생략 가능","at":[7.0,3.3,2.5],"dx":40,"dy":-75},
             {"text":"세대 출입문","at":[4.1,1.6,2.45],"dx":50,"dy":10}])
Pj={"w":1200,"title":"옥내소화전 방수구","highlight":"위치·높이","subtitle":"층마다 · 수평거리 25 m 이하 · 바닥에서 1.5 m 이하 · 호스 40/25 ㎜",
"badge":"옥내소화전설비의 화재안전기술기준(NFTC 102) 2.4.2 · 국립소방연구원공고 제2026-34호(2026. 7. 1. 시행)",
"rows":[
 {"h":350,"panels":[
  {"n":1,"title":"층마다 · 수평거리 (2.4.2.1)","span":6,"scene":"p1.json","callout_pos":"overlay",
   "callouts":[{"label":"각 부분에서 방수구까지","value":"25 m 이하"},{"label":"설치 단위","value":"층마다"}]},
  {"n":2,"title":"설치 높이 (2.4.2.2)","span":6,"scene":"p2.json","callout_pos":"overlay",
   "callouts":[{"label":"바닥으로부터","value":"1.5 m 이하"}]}]},
 {"h":350,"panels":[
  {"n":3,"title":"호스 구경 (2.4.2.3·2.4.2.4)","span":6,"scene":"p3.json","callout_pos":"right","callout_w":230,"callout_top":60,
   "callouts":[{"label":"호스 구경(옥내소화전/호스릴)","value":"40 / 25 ㎜ 이상"},{"label":"호스릴 노즐","value":"쉽게 개폐"}]},
  {"n":4,"title":"복층형 공동주택 (2.4.2.1 단서)","span":6,"scene":"p4.json","callout_pos":"overlay",
   "callouts":[{"label":"세대 출입구가 있는 층에만","value":"설치 가능"}]}]}],
"footer":"AI(Claude) 작성 비축척 3D 개념도 · 함 내부(방수구·호스)는 단순화 · 조문·수치는 국가법령정보센터 원문(2026. 12. 7. 확인) · 생략: 배관·감압장치·방수구 설치 제외(2.8)"}
json.dump(Pj,open('poster.json','w'),ensure_ascii=False,indent=1)
