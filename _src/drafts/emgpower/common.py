def B(a,b,c): return {"type":"box","min":a,"max":b,"color":c}
def R(a,b,d=.03,c='steel'): return {"type":"rod","from":a,"to":b,"dia":d,"color":c}
def P(a,b,d,c): return {"type":"pipe","from":a,"to":b,"dia":d,"color":c}
def S(p,r,c): return {"type":"sphere","pos":p,"r":r,"color":c}
DK='#4a5560'; GN='#2f7d5b'; MT='#8a939c'
def anchor(x,z,y,top=.07):
    """바닥 앵커: 와셔+너트+볼트머리 (패드 속으로 들어간 봉)"""
    return [R([x,y-.14,z],[x,y+top,z],.028),R([x,y,z],[x,y+.012,z],.085,MT),{"type":"rod","from":[x,y+.012,z],"to":[x,y+.04,z],"dia":.052,"color":"#c9a24a"}]
def pad(x0,x1,z0,z1,h=.15): return [B([x0,0,z0],[x1,h,z1],'#b9bdc2')]
def genset(x,z,y=.15,exhaust=True,ceil=2.9):
    """엔진+발전기+방열기+스키드. x=왼쪽 끝, z=중심, 길이 2.6"""
    o=[]; w=.42
    for s in (-1,1): o+=[B([x,y,z+s*w-.05],[x+2.6,y+.16,z+s*w+.05],DK)]
    for a in (.1,.95,1.7,2.45): o+=[B([x+a-.04,y+.02,z-w],[x+a+.04,y+.14,z+w],DK)]
    # 방열기
    o+=[B([x+.02,y+.16,z-.46],[x+.2,y+1.3,z+.46],'#3b444d')]
    for i in range(9): o+=[B([x+.2,y+.28+i*.11,z-.4],[x+.215,y+.32+i*.11,z+.4],'#9aa3ab')]
    o+=[P([x+.2,y+.72,z],[x+.27,y+.72,z],.62,'#22272c')]
    # 엔진 블록
    o+=[B([x+.32,y+.22,z-.24],[x+1.4,y+.78,z+.24],GN),B([x+.38,y+.78,z-.17],[x+1.34,y+.98,z+.17],'#3b9270')]
    for i in range(4):
        o+=[B([x+.43+i*.235,y+.98,z-.12],[x+.6+i*.235,y+1.05,z+.12],DK)]
        o+=[R([x+.5+i*.235,y+.7,z+.24],[x+.5+i*.235,y+.7,z+.33],.05,'#8b5a3a')]
    o+=[P([x+.45,y+.7,z+.34],[x+1.3,y+.7,z+.34],.09,'#8b5a3a'),
        P([x+.55,y+.42,z+.24],[x+.55,y+.42,z+.36],.11,'#e2b22a'),P([x+.75,y+.42,z+.24],[x+.75,y+.42,z+.36],.11,'#e2b22a'),
        B([x+1.0,y+.32,z+.24],[x+1.28,y+.5,z+.34],DK)]
    # 커플링 하우징 + 발전기(교류발전기)
    o+=[P([x+1.4,y+.55,z],[x+1.55,y+.55,z],.62,DK),P([x+1.55,y+.55,z],[x+2.35,y+.55,z],.66,'#2f6db5')]
    for i in range(7): o+=[P([x+1.64+i*.09,y+.55,z],[x+1.665+i*.09,y+.55,z],.69,'#2a5f9e')]
    o+=[P([x+2.35,y+.55,z],[x+2.43,y+.55,z],.5,DK),B([x+1.65,y+.14,z-.3],[x+2.3,y+.28,z+.3],DK),B([x+.5,y+.14,z-.22],[x+1.25,y+.24,z+.22],DK)]
    # 단자함·조작반
    o+=[B([x+1.65,y+.86,z-.22],[x+2.25,y+1.22,z+.22],'#cfd3cc'),B([x+1.75,y+.95,z+.22],[x+2.15,y+1.16,z+.232],'#20262c')]
    for i,c in enumerate(('#3cc35b','#f2c230','#e0443a')): o+=[S([x+1.83+i*.12,y+.905,z+.225],.016,c)]
    if exhaust:
        ex=x+1.2
        o+=[P([ex,y+.98,z],[ex,y+1.2,z],.12,'#8b5a3a'),{"type":"flex","pts":[[ex,y+1.2,z],[ex,y+1.32,z],[ex,y+1.45,z]],"dia":.12},
            P([ex,y+1.45,z],[ex,2.3,z],.12,'#9aa3ab'),{"type":"elbow","pos":[ex,2.3,z],"dia":.12,"color":"#9aa3ab","dirs":[[0,-1,0],[0,0,-1]]},
            P([ex,2.3,z],[ex,2.3,0.0],.12,'#9aa3ab'),B([ex-.14,2.16,0],[ex+.14,2.44,.03],MT)]
    return o
def genanchors(x,z,y=.15,xs=(.18,1.3,2.42)):
    o=[]
    for a in xs:
        for s in (-1,1):
            zz=z+s*.55; o+=[B([x+a-.08,y,z+s*.47 if s>0 else zz-.07],[x+a+.08,y+.02,zz+.07 if s>0 else z-.47],DK)]
            o+=[B([x+a-.012,y+.02,z+s*.47 if s>0 else zz-.04],[x+a+.012,y+.12,zz+.04 if s>0 else z-.47],DK)]
            o+=anchor(x+a+.045,zz+s*.03,y+.02)
    return o
def cabinet(x,z,w=.7,d=.55,h=1.75,y=.1,doors=True,color='#d4d8d2'):
    """축전지반: 문 열린 안쪽에 단마다 축전지가 보이는 캐비닛"""
    t=.025; z0,z1=z-d/2,z+d/2
    o=[B([x,y,z0],[x+w,y+.08,z1],DK),B([x,y+.08,z0],[x+t,y+h,z1],color),B([x+w-t,y+.08,z0],[x+w,y+h,z1],color),
       B([x,y+.08,z0],[x+w,y+h,z0+t],color),B([x,y+h-t,z0],[x+w,y+h,z1],color)]
    n=4; gap=(h-.2)/n
    for i in range(n):
        yy=y+.12+i*gap; o+=[B([x+t,yy,z0+t],[x+w-t,yy+.02,z1-.02],'#6a737c')]
        for k in range(3):
            xx=x+.06+k*(w-.1)/3
            o+=[B([xx,yy+.02,z0+.08],[xx+(w-.1)/3-.03,yy+.22,z1-.06],'#2b4a78')]
            o+=[R([xx+.04,yy+.22,z1-.14],[xx+.04,yy+.25,z1-.14],.03,'#d6262b'),R([xx+.13,yy+.22,z1-.14],[xx+.13,yy+.25,z1-.14],.03,'#1b1d20')]
        o+=[B([x+t,yy+.1,z1-.03],[x+w-t,yy+.13,z1-.015],'#c9a24a')]
    return o
def cabanchor(x,z,w=.7,d=.55,y=.1):
    o=[]
    for xx in (x-.05,x+w+.05):
        for zz in (z-d/2+.1,z+d/2-.08):
            s=-1 if xx<x else 1
            o+=[B([min(xx-.04,x if s<0 else x+w),y,zz-.045],[max(xx+.04,x if s<0 else x+w),y+.02,zz+.045],DK)]+anchor(xx,zz,y+.02,.05)
    return o
