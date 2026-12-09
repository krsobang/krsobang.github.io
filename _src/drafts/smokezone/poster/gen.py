import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def dump(n,objs,cam,room=None,dims=None,labels=None):
    s={"style":"real","camera":cam,"objects":objs,"dims":dims or [],"labels":labels or []}
    if room: s["room"]=room
    json.dump(s,open(n,'w'),ensure_ascii=False)
H=3.2
CURTAIN='#8f9aa6'
def curtain_x(x,z0,z1,w=0.6):   # 천장에서 내려온 고정형 제연경계벽(개념), x 위치에서 z 방향으로
    return [B([x-0.03,H-w,z0],[x+0.03,H,z1],CURTAIN)]
def curtain_z(z,x0,x1,w=0.6):
    return [B([x0,H-w,z-0.03],[x1,H,z+0.03],CURTAIN)]
# p1 하나의 제연구역 면적 1,000 ㎡ 이내 · 직경 60 m 원 (넓은 거실을 제연경계로 둘로 나눔)
o=[{"type":"plane","min":[0.2,0.01,0.2],"max":[7.9,0.013,9.8],"color":"#ffe234","opacity":0.28},
   {"type":"plane","min":[8.1,0.01,0.2],"max":[15.8,0.013,9.8],"color":"#2f8be6","opacity":0.22}]
o+=curtain_x(8.0,0,10)
o+=[{"type":"smoke","pos":[4,H-0.35,5],"n":16,"r":0.45,"sx":2.2,"sz":2.2,"seed":7}]
dump('p1.json',o,{"pos":[8.5,9.5,21],"target":[8,0.8,4.5],"fov":44},{"x":[0,16],"y":[0,H],"z":[0,10],"ceiling":False},
     labels=[{"text":"제연경계(천장에서 내려온 벽)","at":[8.0,H,1.0],"dx":20,"dy":-40},
             {"text":"제연구역 A","at":[5,0.05,3],"dx":10,"dy":-20},{"text":"제연구역 B","at":[12,0.05,3],"dx":0,"dy":-20}])
# p2 거실과 통로는 각각 구획 · 통로 보행중심선 60 m 이하
o=[B([0,0,4.0],[14,H,4.12],'#e8e3d6'),   # 거실/통로 칸막이벽
   {"type":"door","pos":[3.5,0,4.12],"w":0.9,"h":2.1},{"type":"door","pos":[10.5,0,4.12],"w":0.9,"h":2.1},
   {"type":"plane","min":[0.2,0.012,2.0],"max":[13.8,0.016,2.12],"color":"#e8473f","opacity":0.9},
   {"type":"plane","min":[0.2,0.01,0.2],"max":[13.8,0.012,3.9],"color":"#2f8be6","opacity":0.18}]
dump('p2.json',o,{"pos":[10.5,9.5,11.5],"target":[10.5,0.0,3.0],"fov":50},{"x":[0,14],"y":[0,H],"z":[0,8],"ceiling":False},
     dims=[{"from":[0.4,0.05,2.06],"to":[13.6,0.05,2.06],"text":"보행중심선(통로 폭 가운데)","dx":-60,"dy":30}],
     labels=[{"text":"통로(복도)","at":[6,0.05,1.0],"dx":20,"dy":10},{"text":"거실 쪽(벽 너머)","at":[7,H,4.1],"dx":20,"dy":-30}])
# p3 제연경계 폭 0.6 m 이상 · 수직거리 2 m 이내 (단면에 가깝게)
o=[B([1.4,H-0.6,0],[1.46,H,3],CURTAIN),
   {"type":"smoke","pos":[0.6,H-0.3,1.5],"n":12,"r":0.25,"sx":1.2,"sz":2.5,"seed":3}]
dump('p3.json',o,{"pos":[3.6,1.5,9.0],"target":[3.5,1.75,1.2],"fov":40},{"x":[-1,4.5],"y":[0,H],"z":[0,3]},
     dims=[{"from":[1.6,H,2.9],"to":[1.6,H-0.6,2.9],"text":"폭 0.6 m 이상","dx":85,"dy":18},
           {"from":[1.6,H-0.6,2.9],"to":[1.6,0,2.9],"text":"수직거리 2 m 이내","dx":95,"dy":0}],
     labels=[{"text":"제연경계벽","at":[1.43,H-0.4,0.4],"dx":-95,"dy":45},{"text":"천장(반자)","at":[0.6,H,1.5],"dx":-25,"dy":150}])
# p4 2 이상의 층에 미치지 않게 (상하층 + 오픈 보이드)
o=[B([0,3.0,0],[5.5,3.25,6],'concrete'),B([8.5,3.0,0],[12,3.25,6],'concrete'),B([5.5,3.0,0],[8.5,3.25,1.5],'concrete'),B([5.5,3.0,4.5],[8.5,3.25,6],'concrete'),
   {"type":"plane","min":[0.2,0.01,0.2],"max":[11.8,0.013,5.8],"color":"#2f8be6","opacity":0.20},
   {"type":"plane","min":[0.2,3.26,0.2],"max":[11.8,3.263,5.8],"color":"#ffe234","opacity":0.30},
   {"type":"plane","min":[5.5,0.02,1.5],"max":[8.5,6.2,1.503],"color":"#e8473f","opacity":0.22},
   {"type":"plane","min":[5.5,0.02,4.5],"max":[8.5,6.2,4.503],"color":"#e8473f","opacity":0.22},
   {"type":"plane","min":[5.5,0.02,1.5],"max":[5.503,6.2,4.5],"color":"#e8473f","opacity":0.22},
   {"type":"plane","min":[8.497,0.02,1.5],"max":[8.5,6.2,4.5],"color":"#e8473f","opacity":0.22}]
dump('p4.json',o,{"pos":[9.5,9.5,15],"target":[9.5,2.6,3],"fov":46},{"x":[0,12],"y":[0,6.2],"z":[0,6],"ceiling":False},
     labels=[{"text":"아래층 제연구역","at":[4,0.05,5.5],"dx":30,"dy":15},{"text":"위층 제연구역","at":[4,3.27,4.5],"dx":30,"dy":-25},
             {"text":"층 구분 불분명 부분(예: 보이드)","at":[5.5,5.5,3],"dx":20,"dy":-25}])
P={"w":1200,"title":"제연구역은","highlight":"이렇게 나눕니다","subtitle":"1,000 ㎡ 이내 · 직경 60 m 원 안 · 거실과 통로는 각각 · 통로 60 m · 층마다",
"badge":"제연설비의 화재안전기술기준(NFTC 501) 2.1 · 국립소방연구원공고 제2024-52호(2024. 10. 1. 시행)",
"rows":[
 {"h":360,"panels":[
  {"n":1,"title":"면적·크기 (2.1.1.1·2.1.1.4)","span":6,"scene":"p1.json","callout_pos":"overlay",
   "callouts":[{"label":"하나의 제연구역 면적","value":"1,000 ㎡ 이내"},{"label":"원 안에 들어갈 것","value":"직경 60 m"}]},
  {"n":2,"title":"거실·통로 (2.1.1.2·2.1.1.3)","span":6,"scene":"p2.json","callout_pos":"right","callout_w":220,"callout_top":70,
   "callouts":[{"label":"거실과 통로(복도 포함)","value":"각각 구획"},{"label":"통로 보행중심선 길이","value":"60 m 이하"}]}]},
 {"h":360,"panels":[
  {"n":3,"title":"제연경계 (2.1.2.2)","span":6,"scene":"p3.json","callout_pos":"right","callout_w":220,"callout_top":70,
   "callouts":[{"label":"제연경계의 폭","value":"0.6 m 이상"},{"label":"수직거리(단서 있음)","value":"2 m 이내"}]},
  {"n":4,"title":"층 (2.1.1.5)","span":6,"scene":"p4.json","callout_pos":"right","callout_w":220,"callout_top":70,
   "callouts":[{"label":"하나의 제연구역","value":"2 이상의 층 X"},{"label":"층 구분 불분명 부분","value":"별도 구획"}]}]}],
"footer":"AI(Claude) 작성 비축척 3D 개념도 · 바닥 크기·벽 위치는 예시 · 조문·수치는 국가법령정보센터 원문(2026. 12. 10. 확인)만 · 생략: 배출구·유입구·풍도·댐퍼·감지기"}
json.dump(P,open('poster.json','w'),ensure_ascii=False,indent=1)
