import json
W,H,D=6.0,3.6,5.0
GY=2.75   # 격자 상부 표면 높이(예시)
def L(key,pos,**k): return dict({"type":"lib","key":key,"pos":pos},**k)
def grid(x0=0,x1=W,z0=0,z1=3.2,pitch=0.22,t=0.02,h=0.04,col="#dfe3e8"):
    o=[]
    z=z0
    while z<=z1+1e-6:
        o.append({"type":"box","min":[x0,GY-h,z-t/2],"max":[x1,GY,z+t/2],"color":col}); z+=pitch
    x=x0
    while x<=x1+1e-6:
        o.append({"type":"box","min":[x-t/2,GY-h,z0],"max":[x+t/2,GY,z1],"color":col}); x+=pitch
    return o
BR=3.25  # 가지배관 높이(슬래브 3.6 아래)
def branch(z,xs):
    o=[{"type":"pipe","from":[0.2,BR,z],"to":[W-0.2,BR,z],"dia":0.06}]
    for x in xs:
        o.append({"type":"rod","from":[x,BR,z],"to":[x,BR+0.08,z],"dia":0.035,"color":"brass"})
        o.append(L("headUp",[x,BR+0.08,z],s=2.4))
    for x in (1.0,4.0):
        o.append({"type":"rod","from":[x,BR+0.03,z],"to":[x,H,z],"dia":0.018})
    return o
def room(): return {"x":[0,W],"y":[0,H],"z":[0,D]}
def dump(n,s): json.dump(s,open(n,'w'),ensure_ascii=False)
xs=[1.5,3.3,5.1]
# 1) 원칙: 격자 위 + 아래 헤드 (앞쪽은 격자를 잘라 위쪽이 보이게)
o1=grid()+branch(2.6,xs)
for x in (2.4,4.2):
    o1.append({"type":"flex","pts":[[x,BR,2.6],[x,BR-0.2,2.6],[x+0.1,GY+0.2,2.9],[x+0.1,GY+0.01,2.9]],"dia":0.035})
    o1.append(L("headDn",[x+0.1,GY-0.04,2.9],s=2.4))
dump("p1.json",{"style":"real","camera":{"pos":[3.2,2.0,7.8],"target":[3.2,3.05,2.4],"fov":36},"room":room(),"objects":o1,
 "labels":[{"text":"격자 위 헤드","at":[3.3,BR+0.15,2.6],"dx":40,"dy":-60},{"text":"격자 아래 헤드(추가)","at":[4.3,GY-0.12,2.9],"dx":30,"dy":75,"style":"red"}]})
# 3) 450 mm 이상
o3=grid()+branch(2.8,[1.5,3.3,5.1])
dump("p3.json",{"style":"real","camera":{"pos":[4.6,2.45,6.4],"target":[3.0,3.0,2.8],"fov":34},"room":room(),"objects":o3,
 "dims":[{"from":[3.42,GY,2.8],"to":[3.42,BR+0.17,2.8],"text":"450 mm 이상","label_at":[3.42,3.05,2.8],"dx":120}],
 "labels":[{"text":"격자 상부 표면","at":[3.9,GY,3.2],"dx":-10,"dy":60,"style":"light"},{"text":"헤드 반사판","at":[3.3,BR+0.17,2.8],"dx":-150,"dy":-40}]})
# 4) 현행 기준
o4=grid()+branch(1.2,xs)+branch(2.6,xs)
dump("p4.json",{"style":"real","camera":{"pos":[3.0,1.9,8.0],"target":[3.0,3.05,2.0],"fov":38},"room":room(),"objects":o4,
 "labels":[{"text":"격자 위에만 헤드","at":[3.3,BR+0.15,2.6],"dx":-40,"dy":-50},{"text":"개방형 격자 천장","at":[4.6,GY-0.04,3.2],"dx":30,"dy":70,"style":"light"}]})
P={"w":1200,"title":"개방형 격자 천장","highlight":"헤드 위치","subtitle":"원칙은 격자 아래 추가 — 조건을 모두 갖추면 격자 위에만",
"badge":"소방청 업무처리 지침(2021. 3. 16.) · 지침정리집 스-2 · 대조: NFTC 103 2.7.1(국립소방연구원공고 제2026-35호)",
"rows":[
 {"h":350,"panels":[
  {"n":1,"title":"원칙","span":6,"scene":"p1.json","callout_pos":"overlay","callouts":[{"label":"격자 천장 폭","value":"1.2 m 이상"},{"label":"지침","value":"아래에 헤드 추가"}]},
  {"n":2,"title":"예외 조건(모두)","span":6,"image":"p2.png","callout_pos":"overlay","callouts":[{"label":"재료 두께","value":"< 구멍 최소 크기"},{"label":"개구율","value":"70 % 이상"},{"label":"구멍 최소 치수","value":"6.4 mm 이상"}]}]},
 {"h":350,"panels":[
  {"n":3,"title":"격자 위만 둘 때","span":6,"scene":"p3.json","callout_pos":"overlay","callouts":[{"label":"격자 상부 표면 ~ 헤드","value":"450 mm 이상"}]},
  {"n":4,"title":"기준 반영","span":6,"scene":"p4.json","callout_pos":"overlay","callouts":[{"label":"지침정리집(2024. 12.)","value":"미반영"},{"label":"현행 NFTC 103","value":"격자 천장 문구 없음"}]}]}],
"footer":"비축척 3D 개념도 · 격자 간격·천장 높이는 예시, 헤드는 보이도록 확대 · 조문·수치는 지침정리집 원본과 국가법령정보센터 원문(2026. 12. 22. 확인)만 · 생략: 행거 일부, 조명·덕트, NFPA 13 배치간격별 이격거리"}
json.dump(P,open('poster.json','w'),ensure_ascii=False,indent=1)
