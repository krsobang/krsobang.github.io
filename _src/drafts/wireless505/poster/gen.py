"""NFTC 505·NFPC 505 개정(케이블 난연성) 요약 인포그래픽 장면. 무선통신보조설비 기구는 라이브러리에 없어 대표 형상(케이블·지지금구·종단저항·분배기)으로 그림"""
import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def P(a,b,d=.03,c=None):
    o={"type":"pipe","from":a,"to":b,"dia":d}
    if c: o["color"]=c
    return o
def dump(n,objs,cam,labels=None,dims=None):
    json.dump({"style":"real","camera":cam,"room":ROOM,"objects":objs,"labels":labels or [],"dims":dims or []},open(n,'w'),ensure_ascii=False)
H=3.0; ROOM={"x":[0,9],"y":[0,H],"z":[0,2.6]}; CY=2.62; CZ=.07
# 복도 뒤 벽(z=0)을 따라 누설동축케이블(검정) — 지지금구(금속) 예시 간격 3.6 m
cab=[P([.3,CY,CZ],[8.2,CY,CZ],.032,'#1b1b1b')]
br=[]
for x in (.6,4.2,7.8):
    br+=[B([x-.035,CY-.06,0],[x+.035,CY+.05,.12],'galv')]
term=[B([8.2,CY-.05,0],[8.42,CY+.06,.11],'#9aa4ad'),P([8.19,CY,CZ],[8.21,CY,CZ],.05,'brass')]
spl=[B([.05,CY-.18,0],[.32,CY+.12,.09],'#c9cdd2')]
door=[B([2.2,0,0],[3.1,2.1,.04],'#8d6e4f')]
allo=cab+br+term+spl+door
dump('p1.json',allo,{"pos":[3.0,1.7,2.5],"target":[3.6,2.4,0],"fov":48},
     [{"text":"누설동축케이블(대표 형상)","at":[3.8,CY,CZ],"dx":-20,"dy":-60}])
dump('p2.json',allo,{"pos":[2.5,1.4,2.5],"target":[2.5,2.4,0],"fov":72},
     [{"text":"지지금구(금속제·자기제 등)","at":[4.2,CY-.06,.1],"dx":-40,"dy":90}],
     [{"from":[.6,CY+.2,.1],"to":[4.2,CY+.2,.1],"text":"4 m 이내"}])
dump('p3.json',allo,{"pos":[7.3,2.0,1.4],"target":[8.25,2.55,0],"fov":40},
     [{"text":"무반사 종단저항(대표 형상)","at":[8.3,CY-.05,.1],"dx":40,"dy":120}])
dump('p4.json',allo,{"pos":[1.4,1.5,2.5],"target":[4.6,1.4,0],"fov":60},
     [{"text":"피난·통행 공간","at":[5.2,.05,1.3],"dx":0,"dy":-30},
      {"text":"노출 설치 케이블","at":[6.0,CY,CZ],"dx":10,"dy":60}])
P={"w":1200,"title":"무선통신 케이블","highlight":"‘동등 이상’","subtitle":"누설동축케이블·동축케이블 — '불연 또는 난연성' 문구가 바뀌었습니다",
"badge":"NFTC 505 2.2.1.3 · 국립소방연구원공고 제2026-68호 / NFPC 505 제5조제1항제3호 · 소방청고시 제2026-35호 (2026. 12. 24. 시행)",
"rows":[
 {"h":380,"panels":[
  {"n":1,"title":"케이블 성능 문구","span":6,"scene":"p1.json","callout_pos":"overlay","callouts":[{"label":"변경 전","value":"불연 또는 난연성"},{"label":"변경 후 (원문: 난연성 또는 이와 동등 이상)","value":"난연성 또는 동등 이상"}]},
  {"n":2,"title":"지지 간격 — 그대로","span":6,"scene":"p2.json","callout_pos":"overlay","callouts":[{"label":"2.2.1.4 (변경 없음)","value":"4 m 이내"}]}]},
 {"h":380,"panels":[
  {"n":3,"title":"끝부분 · 임피던스 — 그대로","span":6,"scene":"p3.json","callout_pos":"overlay","callouts":[{"label":"2.2.1.7","value":"무반사 종단저항"},{"label":"2.2.2","value":"50 Ω"}]},
  {"n":4,"title":"노출 설치 — 그대로","span":6,"scene":"p4.json","callout_pos":"overlay","callouts":[{"label":"2.2.1.3 뒷부분","value":"피난·통행 장애 없게"}]}]}],
"footer":"비축척 3D 개념도 · 복도 크기·지지금구 간격(3.6 m)·기기 위치는 예시, 설치 적합 판정용 도면이 아님 · 조문·수치는 국가법령정보센터 원문(2026. 12. 31. 확인)만 · 생략: 안테나·분배기·증폭기·옥외안테나"}
json.dump(P,open('poster.json','w'),ensure_ascii=False,indent=1)
