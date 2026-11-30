import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
plt.rcParams['font.family']='Noto Sans CJK JP'
fig,ax=plt.subplots(figsize=(15,8.2),dpi=150); ax.set_xlim(0,30); ax.set_ylim(-2.6,13.2); ax.axis('off')
C=['#2f8be6','#f2c400','#2bb673']
def bldg(x0,n,zones,title,ok,sub,heads):
    ax.text(x0+3.6,12.6,title,ha='center',va='center',fontsize=15,fontweight='bold',color='#1f3150')
    for i in range(n):
        y=1+i*3
        ax.add_patch(Rectangle((x0,y),7.2,0.25,color='#8f979e'))
        ax.text(x0-0.3,y+1.5,f'{i+1}층',ha='right',va='center',fontsize=11,color='#333')
        for k in range(heads[i]):
            hx=x0+0.6+k*(6.0/max(1,heads[i]-1)) if heads[i]>1 else x0+3.6
            ax.plot([hx],[y+2.85],marker='v',ms=7,color='#b8860b')
    ax.add_patch(Rectangle((x0,1+n*3),7.2,0.25,color='#8f979e'))
    for (f0,f1,ci) in zones:
        ax.add_patch(FancyBboxPatch((x0+0.15,1+f0*3+0.35),6.9,(f1-f0+1)*3-0.55,boxstyle='round,pad=0.02,rounding_size=0.2',fc=C[ci],alpha=0.25,ec=C[ci],lw=2.5))
        ax.add_patch(Rectangle((x0+6.4,1+f0*3+0.9),0.4,0.7,color='#c8302a')); 
    ax.text(x0+3.6,-0.4,('O ' if ok else 'X ')+sub,ha='center',va='center',fontsize=13,fontweight='bold',color='#1e7d3a' if ok else '#c00000')
bldg(1,3,[(0,0,0),(1,1,1),(2,2,2)],'원칙: 층마다 방호구역',True,'1개 방호구역 = 1개 층',[5,5,5])
bldg(11.3,3,[(0,1,0),(2,2,2)],'원칙 위반 예',False,'1개 방호구역이 2개 층에 걸침',[5,5,5])
bldg(21.6,3,[(0,2,1)],'단서(2.3.1.3)',True,'층당 헤드 10개 이하 또는 복층형 공동주택',[4,4,4])
ax.text(25.2,-1.3,'→ 3개 층 이내로 할 수 있음',ha='center',fontsize=12,color='#1e7d3a')
ax.text(15,-2.4,'그림 2. NFTC 103 2.3.1.3 방호구역과 층(단면 개념도) — ▼ 헤드, 빨간 사각형 = 유수검지장치(위치는 개념). AI(Claude) 작성 비축척 · 원문 확인값만',ha='center',fontsize=10.5,color='#555')
plt.savefig('fig2.png',bbox_inches='tight',facecolor='white')
