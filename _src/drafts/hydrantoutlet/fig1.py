import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import numpy as np
plt.rcParams['font.family']='Noto Sans CJK JP'
fig,axs=plt.subplots(1,2,figsize=(15,4.6),dpi=150,gridspec_kw={'width_ratios':[1,1]})
L,W=72,30
def floor(ax,pts,title,ok):
    ax.set_xlim(-4,L+4); ax.set_ylim(-7,W+6); ax.set_aspect('equal'); ax.axis('off')
    clip=Rectangle((0,0),L,W,fill=False,lw=2.5,ec='#1f3150');ax.add_patch(clip)
    xs,ys=np.meshgrid(np.linspace(0,L,289),np.linspace(0,W,121))
    d=np.min([np.hypot(xs-px,ys-py) for px,py in pts],axis=0)
    ax.contourf(xs,ys,(d>25).astype(float),levels=[0.5,1.5],colors=['#e8473f'],alpha=0.45)
    for px,py in pts:
        c=Circle((px,py),25,fill=True,fc='#2f8be6',alpha=0.12,ec='#2f8be6',lw=1.8,ls='--');ax.add_patch(c);c.set_clip_path(clip)
        ax.add_patch(Rectangle((px-1.2,py) if py==0 else (px-1.2,py-1.2),2.4,1.2,color='#c62f28'))
    px,py=pts[0]; ax.annotate('',xy=(px+25*np.cos(0.6),py+25*np.sin(0.6)),xytext=(px,py),arrowprops=dict(arrowstyle='->',color='#c00000',lw=2))
    ax.text(px+12*np.cos(0.6)+1,py+12*np.sin(0.6)+2.2,'25 m',color='#c00000',fontsize=13,fontweight='bold')
    ax.text(L/2,W+3.2,title,ha='center',fontsize=14,fontweight='bold',color='#1f3150')
    ax.text(L/2,-4.5,('O ' if ok else 'X ')+('모든 부분이 25 m 원 안' if ok else '빨간 부분이 어느 방수구에서도 25 m 밖'),ha='center',fontsize=13,fontweight='bold',color='#1e7d3a' if ok else '#c00000')
floor(axs[0],[(14,0),(58,0)],'방수구 2개 (예시 바닥 72 m × 30 m)',False)
floor(axs[1],[(14,15),(36,15),(58,15)],'방수구 3개를 기둥 쪽으로 다시 배치',True)
fig.text(0.5,0.04,'그림 1. NFTC 102 2.4.2.1 수평거리 25 m 이하 — 평면 개념도(빨간 사각형 = 옥내소화전 함·방수구, 점선 원 = 반경 25 m). 수평거리는 벽·칸막이를 무시한 평면상 직선거리로 그렸다(일반적 해석). AI(Claude) 작성 비축척 예시',ha='center',fontsize=10.5,color='#555')
plt.savefig('fig1.png',bbox_inches='tight',facecolor='white')
