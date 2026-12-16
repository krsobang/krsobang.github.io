import json,sys
sys.path.insert(0,'..')
from common import *
def dump(n,o,cam,room): json.dump({"style":"real","camera":cam,"objects":o,"dims":[],"labels":[],"room":room},open(n,'w'),ensure_ascii=False)
ROOM={"x":[0,6.6],"y":[0,2.9],"z":[0,4.4]}
full=pad(.7,3.9,.75,2.25)+genset(1.0,1.5)+genanchors(1.0,1.5)
cab=pad(4.55,5.75,.1,.9,.1)+cabinet(4.8,.48)+cabanchor(4.8,.48)
ess=pad(4.55,6.1,.1,.95,.1)+cabinet(4.7,.5,.6)+cabinet(5.34,.5,.6)+cabanchor(4.7,.5,1.24)
dump('p1.json',full+cab,{"pos":[6.3,2.2,4.4],"target":[3.7,.95,.9],"fov":44},ROOM)
dump('p2.json',full,{"pos":[4.7,1.7,4.0],"target":[2.2,.85,1.4],"fov":44},ROOM)
dump('p3.json',full,{"pos":[4.6,.85,3.2],"target":[3.15,.42,1.8],"fov":42},ROOM)
dump('p4.json',ess,{"pos":[7.1,1.8,3.5],"target":[5.1,1.0,.4],"fov":42},{"x":[3.4,8.2],"y":[0,2.9],"z":[0,4.4]})
dump('p5.json',full,{"pos":[.6,.8,4.1],"target":[1.75,.3,2.0],"fov":40},ROOM)
P={"w":1200,"title":"비상전원","highlight":"내진 고정","subtitle":"발전기는 계산 + 앵커 / 비상전원은 전도 X","badge":"소방시설의 내진설계 기준 제17조 · 제3조의2 · 소방청고시 제2026-1호(2026. 3. 1. 시행)",
"rows":[
 {"h":400,"panels":[{"n":1,"title":"대상 — 소화설비의 비상전원","span":12,"scene":"p1.json","callout_w":330,"callout_top":40,
  "callouts":[{"label":"종류(NFTC 103 2.9.2)","value":"자가발전 · 축전지 · 전⁠기⁠저⁠장⁠장⁠치"},{"label":"내진설계 기준","value":"제17조 2개 호"}]}]},
 {"h":330,"panels":[
  {"n":2,"title":"자가발전설비 — 하중 계산","span":6,"scene":"p2.json","callout_pos":"overlay","callouts":[{"label":"제17조제1호","value":"제3조의2제2항"}]},
  {"n":3,"title":"앵커볼트","span":6,"scene":"p3.json","callout_pos":"overlay","callouts":[{"label":"제17조제1호","value":"제3조의2제3항"}]}]},
 {"h":330,"panels":[
  {"n":4,"title":"비상전원 전도 방지","span":6,"scene":"p4.json","callout_pos":"overlay","callouts":[{"label":"제17조제2호","value":"전도 X"}],"tags":[{"text":"축전지반(예)","x":0.2,"y":0.32}]},
  {"n":5,"title":"기초(패드) 확인","span":6,"scene":"p5.json","callout_pos":"overlay","callouts":[{"label":"제3조의2제4항","value":"구조안전성 확인"}]}]}],
"footer":"비축척 3D 개념도 · 조문은 국가법령정보센터 원문(2026. 12. 17. 확인)만 · 발전기·축전지반 형상, 앵커 위치·개수는 예시 · 생략: 연료·배선·급배기 상세"}
json.dump(P,open('poster.json','w'),ensure_ascii=False,indent=1)
