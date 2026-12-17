import json,sys
sys.path.insert(0,'..')
from common import *
def dump(n,o,cam,room): json.dump({"style":"real","camera":cam,"objects":o,"dims":[],"labels":[],"room":room},open(n,'w'),ensure_ascii=False)
elight=[L("elight",[4.0,2.45,0]),L("ext",[4.12,0,.25])]
dump('p1.json',gen()+batt()+elight,{"pos":[6.6,2.1,5.9],"target":[4.35,1.02,.8],"fov":38},ROOM)
dump('p2.json',gen(),{"pos":[4.5,1.75,4.6],"target":[2.15,.95,1.4],"fov":38},ROOM)
dump('p3.json',gen(),{"pos":[3.95,.75,3.05],"target":[3.0,.27,1.9],"fov":34},ROOM)
dump('p4.json',batt(2.2),{"pos":[4.9,1.6,4.6],"target":[2.95,1.08,.4],"fov":38},ROOM)
dump('p5.json',gen(),{"pos":[.75,.75,4.4],"target":[1.9,.35,1.9],"fov":34},ROOM)
P={"w":1200,"title":"비상전원","highlight":"내진 고정","subtitle":"발전기는 계산 + 앵커 / 비상전원은 전도 X","badge":"소방시설의 내진설계 기준 제17조 · 제3조의2 · 소방청고시 제2026-1호(2026. 3. 1. 시행)",
"rows":[
 {"h":400,"panels":[{"n":1,"title":"대상 — 소화설비의 비상전원","span":12,"scene":"p1.json","callout_w":330,"callout_top":40,
  "callouts":[{"label":"종류(NFTC 103 2.9.2)","value":"자가발전 · 축전지 · 전⁠기⁠저⁠장⁠장⁠치"},{"label":"내진설계 기준","value":"제17조 2개 호"}]}]},
 {"h":330,"panels":[
  {"n":2,"title":"자가발전설비 — 하중 계산","span":6,"scene":"p2.json","callout_pos":"overlay","callouts":[{"label":"제17조제1호","value":"제3조의2제2항"}]},
  {"n":3,"title":"앵커볼트","span":6,"scene":"p3.json","callout_pos":"overlay","callouts":[{"label":"제17조제1호","value":"제3조의2제3항"}]}]},
 {"h":330,"panels":[
  {"n":4,"title":"비상전원 전도 방지","span":6,"scene":"p4.json","callout_pos":"overlay","callouts":[{"label":"제17조제2호","value":"전도 X"}],"tags":[{"text":"축전지반·충전기반(예)","x":0.2,"y":0.26}]},
  {"n":5,"title":"기초(패드) 확인","span":6,"scene":"p5.json","callout_pos":"overlay","callouts":[{"label":"제3조의2제4항","value":"구조안전성 확인"}]}]}],
"footer":"비축척 3D 개념도 · 조문은 국가법령정보센터 원문(2026. 12. 17. 확인)만 · 발전기·축전지반 형상, 앵커 위치·개수는 예시 · 생략: 연료·배선·급배기 상세"}
json.dump(P,open('poster.json','w'),ensure_ascii=False,indent=1)
