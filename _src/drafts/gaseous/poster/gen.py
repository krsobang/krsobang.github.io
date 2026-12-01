import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def R(a,b,d=.03,c='dark'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def P(a,b,d,c): return {"type":"pipe","from":a,"to":b,"dia":d,"color":c}
def dump(n,objs,cam,room=None,labels=None,dims=None):
    s={"style":"real","camera":cam,"objects":objs,"dims":dims or [],"labels":labels or []}
    if room: s["room"]=room
    json.dump(s,open(n,'w'),ensure_ascii=False)
def cyl_bank(x0,z,n,color,h=1.45,gap=.34):
    o=[]
    for i in range(n):
        x=x0+i*gap
        o.append(P([x,0,z],[x,h,z],.27,color))
        o.append({"type":"sphere","pos":[x,h,z],"r":.135,"color":color})
        o.append(R([x,h+.1,z],[x,h+.28,z],.05,'steel'))
    o.append(P([x0-.1,h+.3,z],[x0+(n-1)*gap+.1,h+.3,z],.07,'steel'))
    o.append(B([x0-.2,1.0,z-.2],[x0+(n-1)*gap+.2,1.06,z+.2],'#3b4652'))
    return o
def drums(x0,z0,nx,nz,col='#2f6db5'):
    o=[]
    for i in range(nx):
        for j in range(nz):
            x=x0+i*.7; z=z0+j*.7
            o.append(P([x,0,z],[x,.88,z],.58,col)); o.append(P([x,.86,z],[x,.9,z],.6,'#1f3150'))
    return o
ROOM={"x":[0,8],"y":[0,3.4],"z":[0,6]}
# p1: 제4류 위험물 취급 방호구획 — 체적 표시
o=drums(2.2,2.0,4,3)
o.append({"type":"plane","min":[0.1,0.01,0.1],"max":[7.9,0.03,5.9],"color":"#e2a33a","opacity":.35})
lab=[{"text":"제4류 위험물(드럼)","at":[3.2,0.95,3.4],"dx":40,"dy":-70},{"text":"방호구획 체적","at":[0.4,2.6,0.2],"dx":60,"dy":10,"style":"red"}]
dims=[{"from":[0.1,3.2,0.15],"to":[7.9,3.2,0.15]},{"from":[7.9,0,0.15],"to":[7.9,3.4,0.15]}]
dump('p1.json',o,{"pos":[7.6,3.0,5.8],"target":[3.2,0.9,2.2],"fov":55},ROOM,lab,dims)
# p2: 원칙 — 이산화탄소 저장용기
o=cyl_bank(1.2,0.5,6,'#c62f28')
lab=[{"text":"이산화탄소 저장용기","at":[1.6,0.6,0.6],"dx":40,"dy":70}]
dump('p2.json',o,{"pos":[5.2,2.0,5.4],"target":[3.6,1.0,0.5],"fov":44},{"x":[0,5],"y":[0,3],"z":[0,4]},lab)
# p3: 특례 — 불활성가스·할로젠화합물 저장용기 + 설계프로그램
o=cyl_bank(0.9,0.5,4,'#7a8691')+cyl_bank(2.6,0.5,3,'#8e5bb5')
lab=[{"text":"불활성가스 IG 계열","at":[1.4,1.2,0.65],"dx":-60,"dy":-20},{"text":"할로젠화합물 HFC·FK 계열","at":[2.95,1.2,0.65],"dx":110,"dy":10}]
dump('p3.json',o,{"pos":[4.6,1.9,4.6],"target":[2.0,0.9,0.5],"fov":44},{"x":[0,5.5],"y":[0,3],"z":[0,4]},lab)
# p4: 방호구역 — 모든 개구부 자동폐쇄, 압력상승 방지
o=[{"type":"door","pos":[3.4,0,0]},B([0.6,2.2,0],[1.4,2.7,0.08],'#5d6a77'),B([0.7,2.28,0.08],[1.3,2.62,0.1],'#c9ced4')]
o.append({"type":"head_pendent","pos":[2.6,3.0,2.0],"s":2.6}) if False else None
o=[x for x in o if x]
o.append(P([0.5,2.85,2.0],[5,2.85,2.0],.06,'steel')); o.append(R([2.8,2.85,2.0],[2.8,2.6,2.0],.04,'steel')); o.append({"type":"sphere","pos":[2.8,2.55,2.0],"r":.06,"color":"steel"})
lab=[{"text":"개구부 자동폐쇄장치","at":[3.4,1.2,0.1],"dx":-20,"dy":70,"style":"red"},{"text":"압력상승 방지 조치","at":[1.0,2.25,0.1],"dx":30,"dy":50,"style":"red"}]
dump('p4.json',o,{"pos":[4.4,1.6,7.4],"target":[4.6,1.4,0.5],"fov":52},{"x":[0,5.5],"y":[0,3.0],"z":[0,5]},lab)
P_={"w":1200,"title":"위험물 제조소 가스계 약제,","highlight":"CO₂만 되나요?",
 "subtitle":"제4류·방호구획 1,000 m³ 이상 — 2022. 1. 특례 → 2023. 5. 세부기준 반영",
 "badge":"소방청 「가스계소화설비 기술기준 특례적용 지침」(2022. 1. 3.) · 위험물안전관리에 관한 세부기준 제134조·제135조(소방청고시 제2026-30호)",
 "rows":[
  {"h":360,"panels":[{"n":1,"title":"대상: 제4류 · 방호구획 1,000 m³ 이상","span":7,"scene":"p1.json","callout_pos":"overlay","callouts":[{"label":"전역방출방식","value":"체적 1,000 m³ 이상"}]},
                     {"n":2,"title":"원칙(표)","span":5,"scene":"p2.json","callout_w":270,"callout_top":60,"callouts":[{"label":"불활성가스","value":"이산화탄소"},{"label":"할로젠화합물","value":"하론 3종"}]}]},
  {"h":360,"panels":[{"n":3,"title":"특례 → 현행 단서","span":7,"scene":"p3.json","callout_w":300,"callout_top":70,"callouts":[{"label":"조건: 가스계소화설비 설계프로그램","value":"성능인증 기술기준 적합"}]},
                     {"n":4,"title":"IG·HFC 계열 방호구역","span":5,"scene":"p4.json","callout_w":220,"callout_top":40,"callouts":[{"label":"모든 개구부","value":"자동폐쇄장치"},{"label":"방호구역","value":"압력상승 방지"}]}]}],
 "footer":"AI(Claude) 작성 비축척 3D 개념도 · 문구는 소방청 지침 PDF와 국가법령정보센터 원문(2026. 12. 2. 확인)에 있는 것만 · 용기 색은 구분용(실제 도색 기준 아님) · 소방 실무 기준 노트"}
json.dump(P_,open('poster.json','w'),ensure_ascii=False,indent=1)
