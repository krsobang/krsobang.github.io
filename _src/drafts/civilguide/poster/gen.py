import json
def B(a,b,c,**k): d={"type":"box","min":a,"max":b,"color":c}; d.update(k); return d
def R(a,b,d=.03,c='dark'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def P(a,b,d,c): return {"type":"pipe","from":a,"to":b,"dia":d,"color":c}
def dump(n,objs,cam,room=None,labels=None,dims=None):
    s={"style":"real","camera":cam,"objects":objs,"dims":dims or [],"labels":labels or []}
    if room: s["room"]=room
    json.dump(s,open(n,'w'),ensure_ascii=False)
H=3.0
room={"x":[0,10],"y":[0,H],"z":[0,6.0],"safety_line":False}
# p1 겸용 제연설비(공조 덕트)
o=[B([1.0,2.35,2.4],[9.6,2.8,3.2],'#b8c2cb')]
for x in [2.5,5.0,7.5]:
    o.append(B([x-.3,2.28,2.5],[x+.3,2.35,3.1],'#e6e9ec'))
    for k in range(5): o.append(R([x-.27,2.27,2.55+k*.12],[x+.27,2.27,2.55+k*.12],.015,'#8b949c'))
    for zz in [2.42,3.18]: o.append(R([x+.4,2.8,zz],[x+.4,H,zz],.02,'steel'))
o.append(B([0.2,0,2.0],[1.4,1.8,3.6],'#7d8a96'))
o.append(B([1.0,1.4,2.5],[1.4,2.8,3.1],'#b8c2cb'))
o.append(B([0.25,0.3,3.6],[1.35,1.2,3.62],'#2d343b'))
lab=[{"text":"공조 덕트(제연 겸용)","at":[6.2,2.6,3.2],"dx":-40,"dy":60},{"text":"공조기","at":[0.8,1.2,3.6],"dx":30,"dy":-60},{"text":"급·배기구","at":[5.0,2.28,2.8],"dx":40,"dy":70,"style":"red"}]
dump('p1.json',o,{"pos":[8.6,1.5,8.2],"target":[4.4,1.8,2.4],"fov":50},room,lab)
# p2 겸용 비상방송·무선통신(복도 천장 스피커·안테나)
o=[B([0.5,2.7,0.4],[9.5,2.78,0.7],'#8b949c')]
for x in [2.0,5.5,9.0]:
    o.append(P([x,2.98,3.0],[x,3.0,3.0],.26,'#f2f2f2')); o.append(P([x,2.95,3.0],[x,2.98,3.0],.2,'#cfd3d8'))
for x in [3.6,7.2]:
    o.append(R([x,2.6,3.0],[x,H,3.0],.03,'#d0d4d8')); o.append({"type":"sphere","pos":[x,2.58,3.0],"r":.06,"color":"#f4f4f4"})
o.append({"type":"exit_sign","pos":[9.4,2.3,0.02],"w":.5,"h":.18})
lab=[{"text":"방송 스피커(방송설비 겸용)","at":[5.5,2.95,3.0],"dx":-60,"dy":70},{"text":"무선 안테나(통신설비 겸용)","at":[7.2,2.58,3.0],"dx":90,"dy":40,"style":"red"},{"text":"통신 케이블 트레이","at":[3.0,2.7,0.55],"dx":-60,"dy":-50}]
dump('p2.json',o,{"pos":[8.8,1.4,7.4],"target":[4.6,2.2,2.0],"fov":52},room,lab)
# p3 비상조명등(복도, 일반 조명 겸용 vs 예비전원 내장형)
o=[]
for x in [2.0,5.0,8.0]:
    o.append(B([x-.6,2.94,2.85],[x+.6,3.0,3.15],'#f5f6f7')); o.append(B([x-.55,2.92,2.9],[x+.55,2.94,3.1],'#fffbe6'))
o.append({"type":"emergency_light","pos":[6.5,2.5,0.02],"s":1.6})
o.append({"type":"exit_sign","pos":[9.3,2.3,0.02],"w":.5,"h":.18})
o.append({"type":"plane","min":[0.5,0.02,1.2],"max":[9.5,0.04,4.8],"color":"#f5d76e","opacity":.35})
lab=[{"text":"일반 조명(비상전원 연계)","at":[5.0,2.94,3.0],"dx":-40,"dy":70},{"text":"예비전원 내장 비상조명등","at":[6.5,2.4,0.05],"dx":30,"dy":80,"style":"red"},{"text":"바닥 조도 측정면","at":[3.0,0.04,3.8],"dx":-30,"dy":-40}]
dump('p3.json',o,{"pos":[8.8,1.6,8.0],"target":[4.6,1.4,2.2],"fov":50},room,lab)
# p4 공동도급 - 시공범위 구분(구성원 A·B)
o=[{"type":"plane","min":[0.3,0.02,0.5],"max":[4.8,0.04,5.6],"color":"#3aa0e2","opacity":.35},
   {"type":"plane","min":[5.2,0.02,0.5],"max":[9.7,0.04,5.6],"color":"#e98b3a","opacity":.35},
   {"type":"control_panel","pos":[2.0,0,0.5],"w":.9,"d":.45},
   {"type":"hydrant_box","pos":[3.6,0.6,0.0],"s":1.1},
   {"type":"pump_set","pos":[7.4,0,2.6]},
   P([5.6,0.6,1.0],[9.6,0.6,1.0],.15,'red'),P([5.6,0.6,1.0],[5.6,H,1.0],.15,'red')]
lab=[{"text":"구성원 A 시공범위","at":[2.4,0.04,4.2],"dx":-20,"dy":-50,"style":"red"},{"text":"구성원 B 시공범위","at":[7.4,0.04,4.6],"dx":-20,"dy":-40,"style":"red"},{"text":"수신기","at":[2.0,1.6,0.75],"dx":40,"dy":-30},{"text":"소화펌프","at":[7.4,0.8,2.6],"dx":30,"dy":-60}]
dump("p4.json",o,{"pos":[5.0,2.7,9.6],"target":[5.0,0.9,1.6],"fov":52},room,lab)
PS={"w":1200,"title":"겸용설비·공동도급,","highlight":"누가 시공하나","title_size":80,
 "subtitle":"「소방시설공사업법 민원업무처리 기준」(2021. 9.)과 현행 법령","sub_size":30,
 "badge":"소방청 법령자료실 게시(2021. 9. 28.) · 소방시설공사업법 시행령(대통령령 제36432호) · 비상조명등의 화재안전기술기준(NFTC 304)",
 "rows":[
  {"h":330,"panels":[{"n":1,"title":"공조 겸용 제연설비","span":12,"scene":"p1.json","callout_w":250,"callout_top":40,"callouts":[{"label":"기계설비·가스공사업자 시공","value":"착공신고 제외"},{"label":"공사업법 시행령","value":"제4조제1호"}]}]},
  {"h":330,"panels":[{"n":2,"title":"방송·통신 겸용설비","span":12,"scene":"p2.json","callout_w":250,"callout_top":40,"callouts":[{"label":"정보통신공사업자 시공","value":"착공신고 제외"},{"label":"감리 시 소방기술자","value":"배치 예외"}]}]},
  {"h":330,"panels":[{"n":3,"title":"비상조명등 겸용 인정","span":12,"scene":"p3.json","callout_w":250,"callout_top":40,"callouts":[{"label":"조명설비가 NFTC 304 성능 이상","value":"전기공사업자 인정"},{"label":"바닥 조도","value":"1 lx 이상"}]}]},
  {"h":330,"panels":[{"n":4,"title":"공동이행방식 소방기술자","span":12,"scene":"p4.json","callout_w":250,"callout_top":40,"callouts":[{"label":"공동수급 협정서로","value":"1인 공동 배치"},{"label":"범위 구분·발주자 불인정","value":"각각 배치"}]}]}],
 "footer":"AI(Claude) 작성 비축척 3D 개념도 · 문구는 소방청 기준 원본(7쪽)과 국가법령정보센터 원문(2026. 12. 8. 확인)에 있는 것만 · 등록업무 단축방안(④)은 그림 생략 · 소방 실무 기준 노트"}
json.dump(PS,open('poster.json','w'),ensure_ascii=False,indent=1)
