import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
from matplotlib import font_manager as fm
plt.rcParams['font.family']='Noto Sans CJK JP'
RED='#c62828'; NAVY='#1d3557'; GR='#8a939e'
def arrow(ax,a,b,txt,off=(0,0),c=RED,fs=13,ha='center'):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='<|-|>',mutation_scale=12,color=c,lw=1.6))
    ax.text((a[0]+b[0])/2+off[0],(a[1]+b[1])/2+off[1],txt,color=c,fontsize=fs,fontweight='bold',ha=ha,va='center',
            bbox=dict(boxstyle='round,pad=0.25',fc='white',ec=c,lw=1))
def detail(path,w=12,h=7.2,bg='white'):
    fig,(a1,a2)=plt.subplots(1,2,figsize=(w,h),gridspec_kw={'width_ratios':[1,1.05]})
    fig.patch.set_facecolor(bg)
    # 평면: 격자 3x3칸
    p=1.0; t=0.18
    for i in range(4):
        a1.add_patch(Rectangle((i*p-t/2,-t/2),t,3*p+t,color=GR))
        a1.add_patch(Rectangle((-t/2,i*p-t/2),3*p+t,t,color=GR))
    a1.add_patch(Rectangle((1+t/2,1+t/2),p-t,p-t,fc='#fde3e3',ec=RED,lw=1.5,ls='--'))
    arrow(a1,(1+t/2,1.25),(2-t/2,1.25),'',fs=12)
    a1.text(1.5,0.55,'구멍 최소 치수 a\n6.4 mm 이상',color=RED,fontsize=12,fontweight='bold',ha='center',va='center',bbox=dict(boxstyle='round,pad=0.25',fc='white',ec=RED,lw=1))
    arrow(a1,(2-t/2,2.45),(2+t/2,2.45),'',fs=10)
    a1.text(2.35,2.45,'재료 두께 t\n(t < a)',color=NAVY,fontsize=12,fontweight='bold',va='center')
    a1.text(1.5,1.65,'개구부',color=RED,fontsize=13,ha='center',va='center',fontweight='bold')
    a1.text(1.5,-0.55,'개구부의 개구율: 천장 면적의 70 % 이상',ha='center',fontsize=13,fontweight='bold',color=NAVY)
    a1.set_title('① 평면(아래에서 본 격자)',fontsize=15,fontweight='bold',color=NAVY,loc='left')
    a1.set_xlim(-0.4,3.4); a1.set_ylim(-0.9,3.4); a1.set_aspect('equal'); a1.axis('off')
    # 단면
    a2.add_patch(Rectangle((0,4.0),6,0.45,fc='#b9c0c8',ec='#6b7480',hatch='//'))
    a2.text(5.9,4.22,'천장 슬래브',ha='right',va='center',fontsize=12,color='#333')
    a2.plot([0.2,5.8],[3.45,3.45],color=RED,lw=7,solid_capstyle='round')
    a2.text(5.8,3.2,'가지배관',ha='right',fontsize=11,color=RED)
    for x in (1.5,4.5):
        a2.plot([x,x],[3.45,3.7],color='#b8860b',lw=5)
        a2.add_patch(Rectangle((x-0.22,3.7),0.44,0.06,color='#8d6e1f'))
    a2.text(1.5,3.85,'상향식 헤드',ha='center',fontsize=11,color=NAVY,fontweight='bold')
    for i in range(13):
        a2.add_patch(Rectangle((0.1+i*0.47,1.4),0.07,0.22,color=GR))
    a2.plot([0.1,6.0],[1.62,1.62],color=GR,lw=0.8,ls=':')
    a2.text(0.1,1.1,'개방형 격자 천장',fontsize=12,color='#444')
    arrow(a2,(4.5,1.62),(4.5,3.72),'450 mm 이상',off=(0.85,0),fs=13)
    a2.text(3.0,0.35,'격자 상부 표면 ~ 헤드 최소 이격거리',ha='center',fontsize=12,color=NAVY,fontweight='bold')
    a2.set_title('② 단면(격자 위에만 헤드를 둘 때)',fontsize=15,fontweight='bold',color=NAVY,loc='left')
    a2.set_xlim(0,6.2); a2.set_ylim(0,4.6); a2.set_aspect('equal'); a2.axis('off')
    fig.text(0.5,0.015,'비축척 개념도 · 격자 간격·두께는 예시 · 수치는 지침(소방공사 표준시방서 02040 3.6.1 카 인용) 문구만',ha='center',fontsize=11,color='#555')
    plt.tight_layout(rect=(0,0.04,1,1)); fig.savefig(path,dpi=170,facecolor=bg); plt.close(fig)
detail('fig1.png')
# 포스터 패널용(평면만, 왼쪽은 숫자 박스 자리)
fig,a1=plt.subplots(figsize=(10,6)); fig.patch.set_facecolor('#f4f6f8'); p=1.0; t=0.18
for i in range(4):
    a1.add_patch(Rectangle((i*p-t/2,-t/2),t,3*p+t,color=GR)); a1.add_patch(Rectangle((-t/2,i*p-t/2),3*p+t,t,color=GR))
a1.add_patch(Rectangle((1+t/2,1+t/2),p-t,p-t,fc='#fde3e3',ec=RED,lw=1.5,ls='--'))
arrow(a1,(1+t/2,1.25),(2-t/2,1.25),'')
a1.text(1.5,1.65,'a',color=RED,fontsize=20,fontweight='bold',ha='center')
arrow(a1,(2-t/2,2.5),(2+t/2,2.5),'')
a1.text(2.12,2.72,'t',color=NAVY,fontsize=20,fontweight='bold')
a1.text(1.5,-0.5,'a: 구멍 최소 치수   t: 재료 두께',ha='center',fontsize=15,color=NAVY,fontweight='bold')
a1.set_xlim(-3.6,3.5); a1.set_ylim(-0.85,3.3); a1.set_aspect('equal'); a1.axis('off')
plt.tight_layout(); fig.savefig('poster/p2.png',dpi=170,facecolor='#f4f6f8'); plt.close(fig)
