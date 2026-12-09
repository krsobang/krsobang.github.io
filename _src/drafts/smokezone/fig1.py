import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import numpy as np
plt.rcParams['font.family']='Noto Sans CJK JP'
L,W,C=80,30,2.4   # 예시 바닥 80 m x 30 m, 통로 폭 2.4 m
fig,axs=plt.subplots(2,1,figsize=(13,10.5),dpi=150)
def base(ax,title):
    ax.set_xlim(-3,L+3); ax.set_ylim(-10,W+5); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((0,0),L,W,fill=False,lw=2.5,ec='#1f3150'))
    ax.add_patch(Rectangle((0,0),L,C,fc='#d9e6f2',ec='none'))
    ax.plot([0,L],[C,C],color='#1f3150',lw=1.6)   # 거실/통로 칸막이(벽)
    ax.plot([0,L],[C/2,C/2],color='#c00000',lw=1.2,ls=(0,(6,4)))
    ax.text(L/2,W+2.2,title,ha='center',fontsize=14,fontweight='bold',color='#1f3150')
# (가) 나누지 않은 경우
ax=axs[0]; base(ax,'(가) 거실 전체를 1개 구역, 통로를 1개 구역으로 둔 경우 — 부적합')
ax.add_patch(Rectangle((0,C),L,W-C,fc='#e8473f',alpha=0.18,ec='none'))
ax.text(L/2,(W+C)/2+3,'거실 1개 구역  80 m × 27.6 m ≈ 2,208 ㎡',ha='center',fontsize=13,color='#c00000',fontweight='bold')
ax.text(L/2,(W+C)/2-1,'→ 1,000 ㎡ 초과(2.1.1.1), 대각선 ≈ 84.6 m로 직경 60 m 원에도 안 들어감(2.1.1.4)',ha='center',fontsize=11.5,color='#c00000')
ax.annotate('',xy=(L,-3),xytext=(0,-3),arrowprops=dict(arrowstyle='<->',color='#c00000',lw=1.8))
ax.text(L/2,-6.5,'통로 보행중심선 80 m → 60 m 초과(2.1.1.3)',ha='center',fontsize=12,color='#c00000',fontweight='bold')
# (나) 나눈 경우
ax=axs[1]; base(ax,'(나) 거실 3개 구역 + 통로 2개 구역으로 나눈 경우 — 적합(예시)')
cols=['#ffe234','#2f8be6','#3cb371']
for i in range(3):
    x0=i*L/3
    ax.add_patch(Rectangle((x0,C),L/3,W-C,fc=cols[i],alpha=0.2,ec='none'))
    if i: ax.plot([x0,x0],[C,W],color='#5d6670',lw=3)
    cx,cy=x0+L/6,(W+C)/2
    ax.text(cx,cy+2,'거실 구역 %d'%(i+1),ha='center',fontsize=12.5,fontweight='bold',color='#1f3150')
    ax.text(cx,cy-0.8,'≈ 26.7 m × 27.6 m ≈ 736 ㎡\n대각선 ≈ 38.4 m → 직경 60 m 원 안',ha='center',va='top',fontsize=11,color='#1f3150')
ax.plot([40,40],[0,C],color='#5d6670',lw=3)
for a,b in ((0,40),(40,80)):
    ax.annotate('',xy=(b,-3),xytext=(a,-3),arrowprops=dict(arrowstyle='<->',color='#1e7d3a',lw=1.8))
    ax.text((a+b)/2,-6.5,'통로 구역 보행중심선 40 m ≤ 60 m',ha='center',fontsize=11.5,color='#1e7d3a',fontweight='bold')
ax.text(L,-8.8,'회색 굵은 선 = 제연경계 또는 벽(예시)',ha='right',fontsize=10.5,color='#5d6670')
for a in axs: a.set_xlim(-3,L+3)
fig.text(0.5,0.015,'그림 1. NFTC 501 2.1.1 제연구역 구획 — 평면 개념도. 바닥 크기·통로 폭·구획 위치는 설명용 예시이며 판정용 도면이 아니다. 빨간 점선 = 통로 보행중심선. AI(Claude) 작성 비축척',ha='center',fontsize=10,color='#555',wrap=True)
plt.subplots_adjust(hspace=0.08,bottom=0.05,top=0.98)
plt.savefig('fig1.png',bbox_inches='tight',facecolor='white')
