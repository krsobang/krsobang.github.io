def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def R(a,b,d=.03,c='steel'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def P(a,b,d,c): return {"type":"pipe","from":a,"to":b,"dia":d,"color":c}
S=lambda p,r,c: {"type":"sphere","pos":p,"r":r,"color":c}
RED='#b8322a'
def cyl(x,z,h=1.45,r=.135,col=RED,base=.1):
    o=[P([x,base,z],[x,h-r*.4,z],2*r,col),S([x,h-r*.4,z],r*.98,col),
       P([x,h+r*.45,z],[x,h+r*.45+.09,z],.07,'#b08a3c'),B([x-.05,h+r*.45+.05,z-.035],[x+.05,h+r*.45+.13,z+.035],'#8a8f95')]
    return o
def rack(x0,x1,z,r=.135,ys=(.45,1.05),base=.1,anchors=True):
    """벽에 붙인 용기 고정 프레임: 앞·뒤 가로대, 양끝 기둥, 바닥 채널, 바닥 앵커"""
    o=[]
    for y in ys:
        o+=[B([x0-.05,y-.025,z+r+.005],[x1+.05,y+.025,z+r+.03],'#3e4650'),
            B([x0-.05,y-.025,z-r-.03],[x1+.05,y+.025,z-r-.005],'#3e4650')]
    for x in (x0-.07,x1+.07):
        o+=[B([x-.03,0,z-r-.03],[x+.03,ys[-1]+.1,z+r+.03],'#3e4650')]
    o+=[B([x0-.12,0,z-r-.06],[x1+.12,base,z+r+.06],'#56606b')]
    if anchors:
        for x in (x0-.07,x1+.07,(x0+x1)/2):
            for zz in (z-r-.045,z+r+.045):
                o+=[R([x,-.06,zz],[x,base+.05,zz],.03),S([x,base+.05,zz],.026,'steel')]
    return o
def wallbolts(x,y,w,h,z0=0,d=.25):
    o=[]
    for bx in (x-w/2+.06,x+w/2-.06):
        for by in (y+.12,y+h-.06):
            o+=[R([bx,by,z0-.05],[bx,by,z0+d+.03],.03),S([bx,by,z0+d+.03],.024,'steel')]
    return o
def starter(x,z,base=0.05):
    # 기동용기(작은 용기) + 솔레노이드 상자 + 받침 브래킷
    o=[P([x,base+.45,z],[x,base+.95,z],.12,'#2f6b3a'),S([x,base+.95,z],.06,'#2f6b3a'),
       B([x-.06,base+1.0,z-.05],[x+.06,base+1.13,z+.05],'#2d343b'),
       B([x-.1,base+.4,0],[x+.1,base+.45,z+.08],'#3e4650'),B([x-.1,base+.75,0],[x+.1,base+.79,z+.08],'#3e4650')]
    return o
