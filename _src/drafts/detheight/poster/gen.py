import json,sys
sys.path.insert(0,'..')
from common import *
def scene(n,H,W,D,objs,cam,dimx,dimtxt,lb=[]):
    dump(n,{"style":"real","camera":cam,"room":room(H,W,D),"objects":objs,"dims":[hdim(H,dimx if dimx>0 else W+dimx,0.3,dimtxt)],"labels":lb})
door=lambda x:{"type":"door","pos":[x,0,0.02]}
# 1) 4 m 미만
scene('p1.json',3.0,8,6,[door(5.6),L("smoke",[2.8,3.0,4.0],s=2.6),L("heat",[4.6,3.0,4.0],s=2.6)],
      {"pos":[4.2,1.3,7.6],"target":[3.6,2.1,0.8],"fov":46},0.8,"3.0 m(예)",[{"text":"연기","at":[2.8,2.93,4],"dx":0,"dy":55},{"text":"열","at":[4.6,2.93,4],"dx":0,"dy":55}])
# 2) 4~8 m
scene('p2.json',6.5,12,9,[door(8.5),L("smoke",[5,6.5,3.0],s=6),L("heat",[8,6.5,3.0],s=6)],
      {"pos":[6.5,1.6,13.5],"target":[6.0,4.8,2.5],"fov":50},-0.5,"6.5 m(예)",[{"text":"연기","at":[5,6.3,3],"dx":0,"dy":45},{"text":"열(정온식 등)","at":[8,6.3,3],"dx":0,"dy":45}])
# 3) 8~15 m
scene('p3.json',12,18,12,[door(13),L("smoke",[9,12,2.0],s=12),L("flame",[10.5,8.5,0.02],s=14)],
      {"pos":[9.5,2,21],"target":[9,8.5,3],"fov":50},-0.6,"12 m(예)",[{"text":"연기(광전식)","at":[9,11.7,2],"dx":-130,"dy":15},{"text":"불꽃","at":[10.5,8.2,0.02],"dx":0,"dy":50}])
# 4) 15~20 m
scene('p4.json',17.5,22,14,[door(16),L("smoke",[12,17.5,2.5],s=17),L("flame",[13.5,12.5,0.02],s=18)],
      {"pos":[11,2.5,28],"target":[11,12,3],"fov":50},-0.7,"17.5 m(예)",[{"text":"연기(1종)","at":[12,17.1,2.5],"dx":110,"dy":20},{"text":"불꽃","at":[13.5,12.1,0.02],"dx":0,"dy":50}])
# 5) 20 m 이상
scene('p5.json',23,26,16,[door(19),L("btx",[14,20,0.02],s=20),L("flame",[16.5,15,0.02],s=22)],
      {"pos":[13,3.5,36],"target":[13,15,3],"fov":50},-0.8,"23 m(예)",[{"text":"광전식 분리형(송광부)","at":[14,19.6,0.02],"dx":-40,"dy":-60},{"text":"불꽃","at":[16.5,14.5,0.02],"dx":0,"dy":50}])
P={"w":1200,"title":"감지기는","highlight":"부착 높이","subtitle":"천장이 높아질수록 쓸 수 있는 감지기가 줄어듭니다","badge":"NFTC 203 2.4.1 · 표 2.4.1 · 국립소방연구원공고 제2026-10호(2026. 3. 1. 시행)",
"rows":[
 {"h":360,"panels":[{"n":1,"title":"4 m 미만","span":12,"scene":"p1.json","callout_w":360,"callout_top":40,
  "callouts":[{"label":"표 2.4.1","value":"열·연기·불꽃 모두"},{"label":"정온식(스포트형·감지선형)","value":"종별 제한 없음"}]}]},
 {"h":330,"panels":[
  {"n":2,"title":"4 m 이상 8 m 미만","span":6,"scene":"p2.json","callout_pos":"overlay","callouts":[{"label":"정온식","value":"특종 · 1종"},{"label":"이온화식 · 광전식","value":"1종 · 2종"}]},
  {"n":3,"title":"8 m 이상 15 m 미만","span":6,"scene":"p3.json","callout_pos":"overlay","callouts":[{"label":"스포트형 열감지기","value":"표에 없음"},{"label":"차동식","value":"분포형만"}]}]},
 {"h":330,"panels":[
  {"n":4,"title":"15 m 이상 20 m 미만","span":6,"scene":"p4.json","callout_pos":"overlay","callouts":[{"label":"이온화식 · 광전식","value":"1종"},{"label":"2.4.2.4","value":"연기감지기 설치 장소"}]},
  {"n":5,"title":"20 m 이상","span":6,"scene":"p5.json","callout_pos":"overlay","callouts":[{"label":"불꽃 · 광전식(분리형·공기흡입형)","value":"아날로그"},{"label":"비고 2","value":"감광율 5 %/m 미만"}]}]}],
"footer":"비축척 3D 개념도 · 감지기 크기는 보이도록 과장, 천장 높이는 예시 · 조문·수치는 국가법령정보센터 원문(2026. 12. 18. 확인)만 · 생략: 복합형·분포형 상세, 2.4.1 단서 장소"}
json.dump(P,open('poster.json','w'),ensure_ascii=False,indent=1)
