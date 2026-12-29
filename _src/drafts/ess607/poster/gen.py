"""NFTC 607 개정(제2026-66호) 요약 인포그래픽 장면. fire_lib.js(PC 자료실 → load_lib.py) + blog_models.js(bRack·upsCab) 필요"""
import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def P(a,b,d=.065,c=None):
    o={"type":"pipe","from":a,"to":b,"dia":d}
    if c: o["color"]=c
    return o
def R(a,b,d=.025,c='steel'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def L(key,pos,**k): return dict({"type":"lib","key":key,"pos":pos},**k)
def dump(n,objs,cam,labels=None,dims=None):
    json.dump({"style":"real","camera":cam,"room":ROOM,"objects":objs,"labels":labels or [],"dims":dims or []},open(n,'w'),ensure_ascii=False)
H=3.2; ROOM={"x":[0,7],"y":[0,H],"z":[0,6]}; PY=2.75
# 배터리실: 뒤 벽 앞에 배터리 랙 2세트, 오른쪽에 UPS 본체(같은 실 예시)
base=[]
for x in (0.9,2.05,3.2):
    base+=[B([x-.05,0,.1],[x+.81,.1,.82],'concrete'),L("bRack",[x,.1,.16])]
base+=[B([4.45,0,.1],[5.4,.1,.92],'concrete'),L("upsCab",[4.48,.1,.16])]
# 칸막이벽(방화구획 예시) x=6.2
wall=[B([5.9,0,0],[6.15,H,6],'wall')]
# 스프링클러 가지배관 + 상향식 헤드(간격 1.8 m 이상 예시)
spk=[P([.2,PY,2.2],[5.85,PY,2.2])]
for x in (1.1,3.0,4.9):
    spk+=[R([x,PY,2.2],[x,PY+.13,2.2],.03,'brass'),L("headUp",[x,PY+.15,2.2],s=2.4)]
spk+=[{"type":"hanger","pos":[2.05,PY,2.2],"top":H,"dia":.065,"axis":"x"},{"type":"hanger","pos":[3.95,PY,2.2],"top":H,"dia":.065,"axis":"x"}]
det=[L("smokeA",[1.6,H,3.4],s=2.4),L("smokeA",[4.3,H,3.4],s=2.4)]
# 배출설비: 옥외에 면한 벽(z=6 앞벽 대신 왼쪽 외벽 x=0)에 배풍기·덕트
exh=[B([0,2.25,1.25],[.08,2.95,1.95],'#9aa4ad'),B([.08,2.45,1.45],[.75,2.7,1.75],'galv')]
allo=base+wall+spk+det+exh
dump('p1.json',base+wall,{"pos":[3.4,1.9,5.4],"target":[3.0,1.0,.6],"fov":46},
     [{"text":"배터리 랙(대표 형상)","at":[2.45,.9,.8],"dx":60,"dy":150},
      {"text":"UPS 본체(대표 형상)","at":[4.95,1.3,.9],"dx":10,"dy":120}])
dump('p2.json',base+spk,{"pos":[3.2,1.6,5.6],"target":[2.8,2.2,1.6],"fov":46},
     [{"text":"상향식 헤드","at":[3.0,PY+.2,2.2],"dx":-150,"dy":70},
      {"text":"헤드 간격 1.8 m 이상","at":[3.95,PY,2.2],"dx":60,"dy":60,"style":"red"}])
dump('p3.json',base+det+spk,{"pos":[3.0,1.3,5.8],"target":[3.0,2.8,2.6],"fov":50},
     [{"text":"연기감지기(대표 형상)","at":[4.3,H-.05,3.4],"dx":40,"dy":50}])
dump('p4.json',allo,{"pos":[4.9,1.7,5.6],"target":[1.4,1.9,1.4],"fov":58},
     [{"text":"배출설비 — 옥외에 면한 벽(예)","at":[.4,2.58,1.6],"dx":90,"dy":-40}])
P={"w":1200,"title":"UPS실도","highlight":"전기저장시설","subtitle":"20 kWh 초과 리튬·나트륨·레독스플로우 계열 — ESS 또는 UPS 시설",
"badge":"전기저장시설의 화재안전기술기준(NFTC 607) · 국립소방연구원공고 제2026-66호(2026. 12. 24. 시행) · NFPC 607 소방청고시 제2026-36호",
"rows":[
 {"h":380,"panels":[
  {"n":1,"title":"적용범위 — ESS 또는 UPS","span":6,"scene":"p1.json","callout_pos":"overlay","callouts":[{"label":"1.1.1 (개정)","value":"20 kWh 초과"},{"label":"1.7.1.6 (신설)","value":"UPS 정의"}]},
  {"n":2,"title":"스프링클러 — 수치는 그대로","span":6,"scene":"p2.json","callout_pos":"overlay","callouts":[{"label":"2.2.1.2","value":"12.2 L/min·㎡ × 30분"},{"label":"230 ㎡ 이상이면","value":"230 ㎡"}]}]},
 {"h":380,"panels":[
  {"n":3,"title":"감지기 종류","span":6,"scene":"p3.json","callout_pos":"overlay","callouts":[{"label":"2.4.2.1 공기흡입형 또는","value":"아날로그식 연기감지기"}]},
  {"n":4,"title":"방화구획 · 배출설비","span":6,"scene":"p4.json","callout_pos":"overlay","callouts":[{"label":"2.8.1 방화구획 대상","value":"전기저장시설 설치장소"},{"label":"2.6.1.2","value":"18 ㎥/h · ㎡"}]}]}],
"footer":"비축척 3D 개념도 · 실 크기·기기 배치·헤드 수는 예시 · 조문·수치는 국가법령정보센터 원문(2026. 12. 30. 확인)만 · 생략: 비상전원·수동식기동장치·송수구·소화기, 옥외형(컨테이너) 설비"}
json.dump(P,open('poster.json','w'),ensure_ascii=False,indent=1)
