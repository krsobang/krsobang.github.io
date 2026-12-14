import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Wedge
plt.rcParams['font.family']='Noto Sans CJK JP'
fig,axs=plt.subplots(1,2,figsize=(16,6.2),dpi=150)
def room(ax,L,W,t,sub):
    ax.set_xlim(-2.2,L+1.5); ax.set_ylim(-2.4,W+2.0); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((0,0),L,W,fc='#f4f7fb',lw=2.4,ec='#1f3150'))
    ax.text(L/2,W+1.35,t,ha='center',fontsize=14.5,fontweight='bold',color='#1f3150')
    ax.text(L/2,W+0.7,sub,ha='center',fontsize=11,color='#555')
    ax.annotate('',xy=(-0.9,0),xytext=(-0.9,W),arrowprops=dict(arrowstyle='<->',color='#1f3150',lw=1.3))
def heads(ax,xs,y,up):
    for x in xs:
        ax.add_patch(Wedge((x,y),1.0,(20 if up else 200),(160 if up else 340),fc='#2f8be6',alpha=0.18,ec='none'))
        ax.plot(x,y,'s',ms=8,color='#c00000')
# (가) 폭 4.5 m 미만: 긴 변 한쪽 벽 일렬
L,W=14,3.6; ax=axs[0]; room(ax,L,W,'(가) 긴 변의 한쪽 벽에 일렬','2.7.7.8 · 예시: 폭 3.6 m 실')
xs=[1.4+3.6*i for i in range(4)]; heads(ax,xs,0.0,True)
ax.text(-1.05,W/2,'폭 4.5 m 미만(예시)',rotation=90,ha='right',va='center',fontsize=10.5,color='#1f3150')
ax.annotate('',xy=(xs[0],-0.8),xytext=(xs[1],-0.8),arrowprops=dict(arrowstyle='<->',color='#c00000',lw=1.6))
ax.text((xs[0]+xs[1])/2,-1.25,'3.6 m 이내마다',ha='center',va='top',fontsize=11.5,color='#c00000',fontweight='bold')
ax.text(L/2,0.25,'← 긴 변(벽) →',ha='center',fontsize=10.5,color='#777')
# (나) 폭 4.5 m 이상 9 m 이하: 양쪽, 나란히꼴
L,W=14,7.2; ax=axs[1]; room(ax,L,W,'(나) 폭 4.5 m 이상 9 m 이하 — 긴 변 양쪽에 각각 일렬','2.7.7.8 괄호 · 마주보는 헤드가 나란히꼴(평행사변형)')
xa=[1.0+3.6*i for i in range(4)]; xb=[2.8+3.6*i for i in range(4)]
heads(ax,xa,0.0,True); heads(ax,xb,W,False)
ax.plot([xa[0],xb[0],xb[1],xa[1],xa[0]],[0,W,W,0,0],color='#b58900',lw=1.4,ls='--')
ax.text(-1.05,W/2,'4.5 m 이상 9 m 이하',rotation=90,ha='right',va='center',fontsize=10.5,color='#1f3150')
ax.annotate('',xy=(xa[0],-0.8),xytext=(xa[1],-0.8),arrowprops=dict(arrowstyle='<->',color='#c00000',lw=1.6))
ax.text((xa[0]+xa[1])/2,-1.25,'3.6 m 이내마다',ha='center',va='top',fontsize=11.5,color='#c00000',fontweight='bold')
ax.text((xa[0]+xb[1])/2,W/2,'나란히꼴',ha='center',fontsize=11,color='#b58900',fontweight='bold')
fig.text(0.5,0.05,'■ 측벽형 헤드(벽 부착)   파란 부채꼴: 방사 방향 표시(범위 아님) · 측벽 설치는 2.7.1 단서에 따라 폭 9 m 이하 실내에 한함',ha='center',fontsize=11.5,color='#333')
fig.text(0.5,0.015,'비축척 개념도 · 실 크기·헤드 위치는 예시 · (가) "폭 4.5 m 미만" 표기는 (나) 괄호 외의 경우를 나타낸 것(일반적 해석) · 설치 적합 판정용 도면이 아님',ha='center',fontsize=10.5,color='#777')
plt.subplots_adjust(left=0.01,right=0.99,top=0.97,bottom=0.1,wspace=0.05)
plt.savefig('fig2.png',facecolor='white')
