"""라이브러리 정밀 모델 장면 공통 — fire_lib.js(PC 자료실) + blog_models.js 필요"""
def C(a,b): return {"type":"box","min":a,"max":b,"color":"concrete"}
def L(key,pos,**k): return dict({"type":"lib","key":key,"pos":pos},**k)
GX,GZ,PH=.95,1.45,.15
def gen(): return [C([.62,0,.72],[3.58,PH,2.18]),L("genset",[GX,PH,GZ]),L("genEx",[GX,PH,GZ])]
def batt(x=4.75,two=True): return [C([x-.2,0,.06],[x+(1.67 if two else .96),.1,1.02]),L("battCh" if two else "batt",[x,.1,.16])]
def bolt(x,s=1): return [GX+x/1000,PH+.05,GZ+s*(.45+.068)]   # 앵커볼트 위치
ROOM={"x":[0,11],"y":[0,2.9],"z":[0,7]}
