import json
W,H,D=6.0,2.7,5.0
def L(key,pos,**k): return dict({"type":"lib","key":key,"pos":pos},**k)
def room(): return {"x":[0,W],"y":[0,H],"z":[0,D]}
def dump(n,s): json.dump(s,open(n,'w'),ensure_ascii=False)
CAM={"pos":[4.3,1.75,4.2],"target":[2.6,2.2,1.3],"fov":40}
# 1) 실태: 감지기 선로만 연결(미부착) + 부착된 감지기
o1=[L("smoke",[1.6,H,1.6],s=3.2),
    {"type":"box","min":[3.42,H-0.012,1.52],"max":[3.58,H,1.68],"color":"#e9e9e4"},
    {"type":"rod","from":[3.47,H-0.01,1.6],"to":[3.40,H-0.30,1.70],"dia":0.012,"color":"#c62828"},
    {"type":"rod","from":[3.53,H-0.01,1.6],"to":[3.62,H-0.28,1.72],"dia":0.012,"color":"#1d4f91"},
    {"type":"box","min":[2.0,0,0.6],"max":[3.2,0.5,1.3],"color":"#c9a66b"},
    {"type":"box","min":[2.2,0.5,0.7],"max":[3.0,0.85,1.2],"color":"#b8955a"}]
dump("p1.json",{"style":"real","camera":CAM,"room":room(),"objects":o1,
 "labels":[{"text":"선로만 연결(미부착)","at":[3.5,H-0.3,1.7],"dx":40,"dy":60,"style":"red"},{"text":"감지기","at":[1.6,H-0.05,1.6],"dx":70,"dy":50}]})
# 2) 절차: 수신기실 — 감리결과보고서 + 사용승인 신청 증빙
o2=[L("fcp",[2.2,1.4,0.0]),{"type":"door","pos":[4.4,0,0.0],"w":0.9,"h":2.1},L("smoke",[3.0,H,2.2],s=2.2)]
dump("p2.json",{"style":"real","camera":{"pos":[4.6,1.5,5.2],"target":[2.6,1.2,0.4],"fov":42},"room":room(),"objects":o2,
 "labels":[{"text":"수신기","at":[2.2,1.9,0.1],"dx":-80,"dy":-40}]})
# 3) 감리기간 연장: 완공 후 인테리어 공사 중 소방시설 관리·감독
o3=[L("smoke",[1.5,H,2.0],s=2.2),L("smoke",[4.2,H,2.0],s=2.2),L("exit",[3.0,2.25,0.0]),{"type":"door","pos":[3.0,0,0.0],"w":0.9,"h":2.1},
    {"type":"box","min":[0.6,0,2.6],"max":[1.6,1.6,2.75],"color":"#d8d2c4"},
    {"type":"box","min":[4.0,0,1.0],"max":[5.2,0.4,1.8],"color":"#c9a66b"}]
dump("p3.json",{"style":"real","camera":{"pos":[3.2,1.45,5.8],"target":[3.0,1.6,1.0],"fov":44},"room":room(),"objects":o3,
 "labels":[{"text":"피난구유도등","at":[3.0,2.35,0.05],"dx":70,"dy":-30},{"text":"칸막이·자재 반입(예)","at":[1.1,1.6,2.7],"dx":60,"dy":-50,"style":"light"}]})
o4=[L("smoke",[1.5,H,2.0],s=2.2),L("smoke",[4.2,H,2.0],s=2.2),L("exit",[3.0,2.25,0.0]),{"type":"door","pos":[3.0,0,0.0],"w":0.9,"h":2.1},L("fcp",[1.2,1.4,0.0])]
dump("p4.json",{"style":"real","camera":{"pos":[3.4,1.45,5.8],"target":[2.6,1.5,0.6],"fov":44},"room":room(),"objects":o4,
 "labels":[{"text":"준공된 실(예)","at":[3.3,1.2,0.05],"dx":110,"dy":-60}]})
P={"w":1200,"title":"감리결과보고서","highlight":"제출 시점","subtitle":"사용승인 신청을 증빙한 뒤에 — 지침(2020. 8.)이 시행규칙(2021. 6. 10.)으로",
"badge":"소방청 「소방시설 완공검사제도 개선·시행지침」(소방산업과-2650, 2020. 8. 3.) · 대조: 소방시설공사업법 시행규칙 제16조·제19조(행정안전부령 제654호)",
"rows":[
 {"h":330,"panels":[
  {"n":1,"title":"지침이 본 실태","span":6,"scene":"p1.json","callout_pos":"overlay","callouts":[{"label":"제출 강요 받은 감리자","value":"79.5 %"},{"label":"완공~사용승인","value":"평균 34.3일"}]},
  {"n":2,"title":"절차 개선 → 현행 반영","span":6,"scene":"p2.json","callout_pos":"overlay","callouts":[{"label":"감리결과보고서 첨부","value":"사용승인 신청 증빙"},{"label":"현행 시행규칙","value":"제19조제4호"}]}]},
 {"h":330,"panels":[
  {"n":3,"title":"감리기간 연장(권장)","span":6,"scene":"p3.json","callout_pos":"overlay","callouts":[{"label":"지침","value":"착공 ~ 사용승인일"},{"label":"현행 제16조(상주)","value":"~ 완공검사증명서"}]},
  {"n":4,"title":"감리철수 보고","span":6,"scene":"p4.json","callout_pos":"overlay","callouts":[{"label":"지침","value":"사용승인 후 소방서 보고"},{"label":"현행 법령 본문(별표 제외)","value":"관련 문구 없음"}]}]}],
"footer":"비축척 3D 개념도 · 실 크기·자재는 예시 · 수치·조문은 지침 원본과 국가법령정보센터 원문(2026. 12. 24. 확인)만 · 생략: 별표 3 일반 공사감리기간, 부분완공검사, 처리기한"}
json.dump(P,open('poster.json','w'),ensure_ascii=False,indent=1)
