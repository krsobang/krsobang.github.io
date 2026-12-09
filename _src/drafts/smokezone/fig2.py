import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
plt.rcParams['font.family']='Noto Sans CJK JP'
fig,axs=plt.subplots(1,2,figsize=(14,4.6),dpi=150)
def dim(ax,x,y0,y1,t,c='#c00000',side=1):
    ax.annotate('',xy=(x,y1),xytext=(x,y0),arrowprops=dict(arrowstyle='<->',color=c,lw=1.8))
    ax.text(x+0.12*side,(y0+y1)/2,t,color=c,fontsize=12,fontweight='bold',va='center',ha='left' if side>0 else 'right')
def slab(ax,y,x0=0,x1=8):
    ax.add_patch(Rectangle((x0,y),x1-x0,0.25,fc='#c9d3dc',ec='#5d6670',hatch='//',lw=1))
def floor(ax):
    ax.add_patch(Rectangle((0,-0.2),8,0.2,fc='#9fb7a6',ec='#5d6670',lw=1)); ax.text(7.9,0.08,'바닥',ha='right',fontsize=11,color='#1f3150')
# (가) 보가 제연경계
ax=axs[0]; ax.set_xlim(-0.3,8.3); ax.set_ylim(-0.6,4.3); ax.set_aspect('equal'); ax.axis('off')
slab(ax,3.6); floor(ax)
ax.add_patch(Rectangle((3.6,2.9),0.5,0.7,fc='#4f5b68',ec='#2d343b',hatch='\\\\',lw=1))
ax.text(4.35,3.15,'보(제연경계)',fontsize=11.5,color='#1f3150',fontweight='bold')
dim(ax,3.35,3.6,2.9,'폭 0.6 m 이상',side=-1)
dim(ax,3.35,2.9,0.0,'수직거리 2 m 이내',side=-1)
ax.text(0.1,3.85,'천장 슬래브',fontsize=11,color='#1f3150')
ax.text(4,4.15,'(가) 보를 제연경계로 쓰는 경우',ha='center',fontsize=13.5,fontweight='bold',color='#1f3150')
# (나) 반자 + 제연경계벽
ax=axs[1]; ax.set_xlim(-0.3,8.3); ax.set_ylim(-0.6,4.3); ax.set_aspect('equal'); ax.axis('off')
slab(ax,3.6); floor(ax)
ax.add_patch(Rectangle((0,3.1),8,0.06,fc='#e8e3d6',ec='#8a8170',lw=1)); ax.text(0.1,2.85,'반자(천장 마감)',fontsize=11,color='#1f3150')
ax.add_patch(Rectangle((4.0,2.5),0.08,0.6,fc='#8f9aa6',ec='#2d343b',lw=1))
ax.add_patch(Rectangle((4.0,3.16),0.08,0.44,fc='#8f9aa6',ec='#2d343b',lw=1,alpha=0.6))
ax.text(4.3,2.7,'제연경계벽',fontsize=11.5,color='#1f3150',fontweight='bold')
dim(ax,3.75,3.1,2.5,'폭 0.6 m 이상',side=-1)
dim(ax,3.75,2.5,0.0,'수직거리 2 m 이내',side=-1)
ax.text(4,4.15,'(나) 반자 아래로 제연경계벽을 내리는 경우',ha='center',fontsize=13.5,fontweight='bold',color='#1f3150')
fig.text(0.5,0.0,'그림 2. 제연경계의 폭·수직거리 재는 곳 — 원문 정의(1.7.1.5) "제연경계가 면한 천장 또는 반자로부터 그 제연경계의 수직하단 끝부분까지", (1.7.1.6) "제연경계의 하단 끝으로부터 그 수직한 하부 바닥면까지".\n2.1.2.2 단서: 구조상 불가피한 경우는 수직거리 2 m를 초과할 수 있다. AI(Claude) 작성 비축척 단면 개념도',ha='center',fontsize=9.8,color='#555')
plt.subplots_adjust(bottom=0.1,wspace=0.05)
plt.savefig('fig2.png',bbox_inches='tight',facecolor='white')
