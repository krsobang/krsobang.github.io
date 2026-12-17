import json
def L(key,pos,**k): return dict({"type":"lib","key":key,"pos":pos},**k)
def room(H,W,D): return {"x":[0,W],"y":[0,H],"z":[0,D]}
def hdim(H,x,z,text):
    return {"from":[x,0.02,z],"to":[x,H-0.02,z],"text":text,"label_at":[x,H*0.5,z]}
def dump(n,spec): json.dump(spec,open(n,'w'),ensure_ascii=False)
