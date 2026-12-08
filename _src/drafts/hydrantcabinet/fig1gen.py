import json
def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def R(a,b,d=.03,c='steel'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
o=[B([0.5,0,0],[1.4,3.0,0.55],'#9fa5ad')]
x,y,z,w,h,d=0.95,0.75,0.55,.72,.92,.18
o.append({"type":"hydrant_box","pos":[x,y,z],"w":w,"h":h,"d":d})
for bx in (x-w/2+.07,x+w/2-.07):
    for by in (y+.08,y+h-.08): o+=[R([bx,by,z-0.08],[bx,by,z+d+.04],.035),{"type":"sphere","pos":[bx,by,z+d+.04],"r":0.026,"color":"steel"}]
o.append(B([2.9,0,0.35],[3.9,0.12,0.8],'#9aa3ab'))
o.append({"type":"hydrant_box","pos":[3.4,0.12,0.42],"w":.85,"h":1.35,"d":.32})
for bx in (2.98,3.82):
    for bz in (0.45,0.72): o+=[R([bx,-0.05,bz],[bx,0.2,bz],.04),{"type":"sphere","pos":[bx,0.2,bz],"r":0.03,"color":"steel"}]
spec={"w":1600,"h":1000,"title":"그림 1. 소화전함 고정 — 기둥에 붙인 벽부형 함과 바닥에 세운 함 (비축척 입체 개념도)",
"note":"원문: 소화전함은 구조부재인 내력벽·바닥 또는 기둥 등에 고정, 바닥 설치 시 지진하중에 의해 전도가 발생하지 않도록(제16조제2호), 지진하중은 제3조의2제2항으로 계산·앵커볼트는 제3조의2제3항, 하중 450 N 이하이고 내력벽 또는 기둥에 설치하면 직경 8 mm 이상 고정용 볼트 4개 이상 가능(제16조제3호 단서). 볼트 위치·받침대 형상은 예시. AI 작성 비축척 — 생략: 배관·방수구·호스, 앵커 상세, 내력벽.",
"camera":{"pos":[5.6,2.0,5.0],"target":[2.3,1.0,0.6],"fov":44},
"room":{"x":[0,5.5],"y":[0,3.0],"z":[0,4]},"objects":o,"dims":[],
"labels":[
 {"text":"기둥(구조부재)","at":[0.95,2.6,0.55],"dx":-40,"dy":-40},
 {"text":"벽부형 함 — 450 N 이하면 Ø8 mm 이상 볼트 4개 이상 가능","at":[1.24,1.59,0.77],"dx":40,"dy":-130,"style":"red"},
 {"text":"바닥에 세운 함 — 전도 없게(제16조제2호), 앵커는 제3조의2제3항","at":[3.82,0.2,0.72],"dx":40,"dy":120,"style":"red"},
 {"text":"문 개폐 장애 없게 (제16조제1호)","at":[3.4,1.0,0.74],"dx":150,"dy":-120}]}
json.dump(spec,open('fig1.json','w'),ensure_ascii=False)
