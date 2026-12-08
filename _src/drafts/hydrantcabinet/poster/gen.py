import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def R(a,b,d=.03,c='steel'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def dump(n,objs,cam,room=None):
    s={"style":"real","camera":cam,"objects":objs,"dims":[],"labels":[]}
    if room: s["room"]=room
    json.dump(s,open(n,'w'),ensure_ascii=False)
def hb(x,y,z=0.0,w=.75,h=.95,d=.18,bolts=True):
    o=[{"type":"hydrant_box","pos":[x,y,z],"w":w,"h":h,"d":d}]
    if bolts:
        for bx in (x-w/2+.07,x+w/2-.07):
            for by in (y+.08,y+h-.08):
                o+=[R([bx,by,z-0.06],[bx,by,z+d+.04],.03),{"type":"sphere","pos":[bx,by,z+d+.04],"r":0.024,"color":"steel"}]
    return o
# p1 대상: 복도 벽의 옥내소화전함 2개 + 스프링클러 배관
o=hb(1.6,0.6,bolts=False)+hb(4.6,0.6,bolts=False)
o+=[{"type":"pipe","from":[0,2.7,0.6],"to":[6.5,2.7,0.6],"dia":0.1,"color":"#c62f28"}]
dump('p1.json',o,{"pos":[5.0,1.5,4.2],"target":[3.9,1.1,0.3],"fov":46},{"x":[0,6.5],"y":[0,3.0],"z":[0,4]})
# p2 파손·변형·개폐: 함 1개 + 문 열림 표현(문짝 판을 비스듬히 대신 앞으로 띄운 판)
o=hb(1.4,0.6,bolts=False)
o+=[B([1.85,0.63,0.20],[1.88,1.52,0.75],'#d8392f')]  # 열린 문짝(옆으로 젖힌 모습, 개념)
dump('p2.json',o,{"pos":[3.4,1.6,2.9],"target":[1.4,1.05,0.2],"fov":42},{"x":[0,3.5],"y":[0,2.6],"z":[0,3]})
# p3 구조부재: 기둥(콘크리트)에 붙인 함, 옆 경량 칸막이벽
o=[B([1.6,0,0],[2.4,3.0,0.6],'concrete'),B([2.4,0,0.15],[5.5,3.0,0.25],'#e8e3d6')]
o+=hb(2.0,0.6,z=0.6,w=.7)
dump('p3.json',o,{"pos":[4.8,1.8,3.8],"target":[2.4,1.2,0.4],"fov":44},{"x":[0,6],"y":[0,3.0],"z":[0,4],"left":False})
# p4 지진하중 → 앵커: 함 + 앵커 확대
o=hb(1.4,0.6)
dump('p4.json',o,{"pos":[2.9,1.5,2.4],"target":[1.4,1.05,0.15],"fov":40},{"x":[0,3],"y":[0,2.6],"z":[0,3]})
# p5 450N 단서: 내력벽에 볼트 4개(정면 근접)
o=hb(1.3,0.6,w=.65,h=.85)
dump('p5.json',o,{"pos":[2.0,1.4,2.0],"target":[1.0,1.05,0.1],"fov":40},{"x":[0,3],"y":[0,2.6],"z":[0,3]})
# p6 바닥 설치(자립형): 받침대 + 바닥 앵커
o=[B([0.95,0,0.35],[1.85,0.12,0.75],'#9aa3ab')]
o+=[{"type":"hydrant_box","pos":[1.4,0.12,0.4],"w":.8,"h":1.3,"d":.3}]
for x in (1.02,1.78):
    for z in (0.42,0.68): o+=[R([x,-0.05,z],[x,0.18,z],.035),{"type":"sphere","pos":[x,0.18,z],"r":0.03,"color":"steel"}]
dump('p6.json',o,{"pos":[3.6,1.9,3.6],"target":[1.4,0.75,0.5],"fov":44},{"x":[0,4],"y":[0,3],"z":[0,4]})
P={"w":1200,"title":"소화전함도","highlight":"내진 고정 대상","subtitle":"문은 열리게, 함은 구조부재에, 바닥에 세우면 넘어지지 않게",
"badge":"소방시설의 내진설계 기준 제16조 · 제3조의2 · 소방청고시 제2026-1호(2026. 3. 1. 시행)",
"rows":[
 {"h":380,"panels":[{"n":1,"title":"어떤 함인가요","span":12,"scene":"p1.json","callout_w":310,"callout_top":50,
   "callouts":[{"label":"제16조(소화전함)","value":"소화전함"},{"label":"적용범위 제2조①","value":"옥내소화전·스프링클러·물분무등"}]}]},
 {"h":330,"panels":[
   {"n":2,"title":"지진 뒤에도 문이 열려야","span":6,"scene":"p2.json","callout_pos":"overlay",
    "callouts":[{"label":"제16조제1호","value":"파손·변형 X"},{"label":"","value":"개폐 장애 X"}]},
   {"n":3,"title":"어디에 고정","span":6,"scene":"p3.json","callout_pos":"overlay",
    "callouts":[{"label":"구조부재인","value":"내력벽·바닥·기둥 등"}],
    "tags":[{"text":"기둥","x":0.42,"y":0.18},{"text":"칸막이벽(예)","x":0.72,"y":0.62}]}]},
 {"h":330,"panels":[
   {"n":4,"title":"하중 계산 → 앵커","span":6,"scene":"p4.json","callout_pos":"overlay",
    "callouts":[{"label":"지진하중","value":"제3조의2제2항"},{"label":"앵커볼트","value":"제3조의2제3항"}]},
   {"n":5,"title":"450 N 단서","span":6,"scene":"p5.json","callout_pos":"overlay",
    "callouts":[{"label":"450 N 이하 + 내력벽·기둥","value":"Ø8 mm↑ 볼트 4개↑"}]}]},
 {"h":320,"panels":[{"n":6,"title":"바닥에 세우는 함","span":12,"scene":"p6.json","callout_w":330,"callout_top":40,
   "callouts":[{"label":"제16조제2호","value":"전도 없게"},{"label":"단서(450 N)는 내력벽·기둥만","value":"바닥은 계산·앵커"}],
   "tags":[{"text":"받침대·바닥 앵커(예)","x":0.42,"y":0.88}]}]}],
"footer":"AI(Claude) 작성 비축척 3D 개념도 · 수치는 국가법령정보센터 원문(2026. 12. 9. 확인)에 있는 것만 표시 · 문 열림·볼트 위치는 예시 · 소방 실무 기준 노트"}
json.dump(P,open('poster.json','w'),ensure_ascii=False,indent=1)
