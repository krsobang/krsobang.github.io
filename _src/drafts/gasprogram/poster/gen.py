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
def nozzle_run(z,xs,y=2.75,col='steel',x0=0.3,x1=None):
    x1=x1 or xs[-1]+.3
    o=[P([x0,y,z],[x1,y,z],.08,col)]
    for x in xs:
        o.append(R([x,y,z],[x,y-.25,z],.04,col)); o.append({"type":"sphere","pos":[x,y-.28,z],"r":.06,"color":"#b9bec4"})
    return o
# p1 허가동의: 저장용기실 + 설계프로그램 성능인증서
o=cyl_bank(0.8,0.5,5,'#8e5bb5')
o.append({"type":"control_panel","pos":[3.6,0,0.35],"w":.8,"d":.4})
o.append(P([1.48,1.75,0.5],[1.48,2.7,0.5],.08,'steel')); o.append(P([1.48,2.7,0.5],[4.8,2.7,0.5],.08,'steel'))
lab=[{"text":"저장용기(설계프로그램 성능인증 품명·형식)","at":[1.3,1.0,0.65],"dx":60,"dy":80,"style":"red"},{"text":"제어반","at":[3.6,1.5,0.6],"dx":60,"dy":-40}]
dump('p1.json',o,{"pos":[5.0,1.9,5.0],"target":[2.4,1.1,0.5],"fov":46},{"x":[0,5],"y":[0,3],"z":[0,4]},lab)
# p2 착공 전: 방호구역별 제품검사 결과서
o=[{"type":"plane","min":[0.2,0.02,0.3],"max":[3.9,0.04,4.7],"color":"#3aa0e2","opacity":.32},
   {"type":"plane","min":[4.1,0.02,0.3],"max":[7.8,0.04,4.7],"color":"#e98b3a","opacity":.32},
   B([3.95,0,0],[4.05,3.0,5.0],'#d9d2c3')]
o+=nozzle_run(2.5,[1.2,2.8],x0=0.2,x1=3.85)+nozzle_run(2.5,[5.2,6.8],x0=4.15,x1=7.8)
lab=[{"text":"방호구역 A","at":[2.0,0.04,3.8],"dx":-30,"dy":-50,"style":"red"},{"text":"방호구역 B","at":[6.0,0.04,3.8],"dx":-30,"dy":-50,"style":"red"},{"text":"분사헤드","at":[2.8,2.47,2.5],"dx":50,"dy":60}]
dump('p2.json',o,{"pos":[4.0,2.6,9.6],"target":[4.0,1.2,2.0],"fov":52},{"x":[0,8],"y":[0,3.0],"z":[0,5]},lab)
# p3 시공 중 변경: 배관 경로·구경 변경
o=[P([0.3,2.75,1.0],[2.6,2.75,1.0],.08,'steel'),P([2.6,2.75,1.0],[6.5,2.75,1.0],.08,'#9aa3ab'),
   P([2.6,2.75,1.0],[2.6,2.75,3.0],.11,'red'),P([2.6,2.75,3.0],[6.5,2.75,3.0],.11,'red')]
for x in [3.8,5.6]:
    o.append(R([x,2.75,1.0],[x,2.5,1.0],.04,'#9aa3ab')); o.append({"type":"sphere","pos":[x,2.47,1.0],"r":.06,"color":"#c9cdd1"})
    o.append(R([x,2.75,3.0],[x,2.5,3.0],.04,'red')); o.append({"type":"sphere","pos":[x,2.47,3.0],"r":.06,"color":"#b9bec4"})
o.append({"type":"door","pos":[1.2,0,0]})
lab=[{"text":"설계(제품검사) 경로","at":[5.0,2.75,1.0],"dx":40,"dy":-40},{"text":"변경 시공 경로·구경","at":[5.0,2.75,3.0],"dx":40,"dy":70,"style":"red"}]
dump('p3.json',o,{"pos":[3.6,1.0,9.2],"target":[3.6,2.3,2.0],"fov":46},{"x":[0,7],"y":[0,3.0],"z":[0,5]},lab)
# p4 성능시험·완공: 도면 = 결과서류 = 시공설비
o=cyl_bank(0.6,0.5,3,'#8e5bb5')
o.append(P([1.28,1.75,0.5],[1.28,2.75,0.5],.08,'steel')); o.append(P([1.28,2.75,0.5],[1.28,2.75,2.6],.08,'steel'))
o+=nozzle_run(2.6,[3.0,5.0],x0=1.28,x1=5.6)
o.append({"type":"door","pos":[4.4,0,0]})
o.append(B([5.92,0.9,1.6],[5.98,1.75,2.7],'#f3f3ee')); o.append(B([5.92,0.9,3.0],[5.98,1.75,4.1],'#f3f3ee'))
lab=[{"text":"완공 도면","at":[5.92,1.75,2.15],"dx":-60,"dy":-40},{"text":"제품검사 결과서류","at":[5.92,1.75,3.55],"dx":30,"dy":-60},{"text":"시공설비","at":[3.0,2.47,2.6],"dx":-40,"dy":70,"style":"red"}]
dump('p4.json',o,{"pos":[2.6,1.7,9.6],"target":[3.0,1.4,2.2],"fov":50},{"x":[0,6],"y":[0,3.0],"z":[0,5]},lab)
PS={"w":1200,"title":"가스계 설계프로그램,","highlight":"결과서류부터","title_size":76,
 "subtitle":"소방청 「가스계소화설비 성능인증 및 제품검사 확인 재강조」(2021. 2. 9.)","sub_size":30,
 "badge":"소방청 법령자료실 게시(2021. 8. 6.) · 소방시설법 제40조 · 소방용품품질관리규칙 제22조 · 가스계소화설비 설계프로그램 기술기준(소방청고시 제2026-11호)",
 "rows":[
  {"h":330,"panels":[{"n":1,"title":"허가동의: 성능인증서 확인","span":12,"scene":"p1.json","callout_w":260,"callout_top":40,"callouts":[{"label":"설계프로그램 성능인증서","value":"품명·형식"},{"label":"확인 경로","value":"기술원 공개 승인정보"}]}]},
  {"h":330,"panels":[{"n":2,"title":"착공 전: 방호구역별 제품검사","span":12,"scene":"p2.json","callout_w":260,"callout_top":40,"callouts":[{"label":"결과서류 발급","value":"방호구역별 착공 전"},{"label":"제출","value":"착공신고 또는 감리자"}]}]},
  {"h":330,"panels":[{"n":3,"title":"시공 중 변경","span":12,"scene":"p3.json","callout_w":260,"callout_top":40,"callouts":[{"label":"배관구경·길이 등 변경","value":"제품검사 다시"},{"label":"확인","value":"감리원 검토 후 시공"}]}]},
  {"h":330,"panels":[{"n":4,"title":"성능시험·완공: 3가지 일치","span":12,"scene":"p4.json","callout_w":260,"callout_top":40,"callouts":[{"label":"완공 도면 = 결과서류","value":"= 시공설비"},{"label":"감리결과보고서","value":"결과서류 포함"}]}]}],
 "footer":"비축척 3D 개념도 · 바닥 크기·용기 수 등은 예시 · 문구는 소방청 공문·붙임과 국가법령정보센터 원문(2026. 12. 11. 확인)에 있는 것만 · 생략: 성능인증 시험 절차 · 소방 실무 기준 노트"}
json.dump(PS,open('poster.json','w'),ensure_ascii=False,indent=1)
