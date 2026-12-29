import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
plt.rcParams['font.family']='Noto Sans CJK KR'
BG='#eef1f4'; WALL='#d9d2c5'; FL='#8a93a0'; NAVY='#1f2f4a'; RED='#c62828'
def fig():
    f=plt.figure(figsize=(6.4,3.55),dpi=200); ax=f.add_axes([0,0,1,1]); ax.set_xlim(0,12.8); ax.set_ylim(0,7.1); ax.axis('off'); f.patch.set_facecolor(BG); return f,ax
def building(ax,x0,w=3.0,n=10,fh=0.48,y0=0.35,hl=(4,10),lab=True):
    ax.add_patch(Rectangle((x0-0.3,y0-0.1),w+0.6,0.1,color='#6d7480'))
    for i in range(n):
        y=y0+i*fh; c='#f6d9a8' if hl[0]<=i+1<=hl[1] else WALL
        ax.add_patch(Rectangle((x0,y),w,fh,fc=c,ec=FL,lw=0.8))
        for k in range(3): ax.add_patch(Rectangle((x0+0.3+k*0.95,y+fh*0.28),0.55,fh*0.45,fc='#9fb7cc',ec='#5f7385',lw=0.5))
        if lab: ax.text(x0-0.12,y+fh/2,f'{i+1}층',ha='right',va='center',fontsize=6.5,color=NAVY)
def box(ax,x,y,w,h,t,c,fs=8.5,ec=NAVY):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.06',fc=c,ec=ec,lw=1)); ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,color=NAVY)
X=7.4
# P1
f,ax=fig(); building(ax,X)
ax.annotate('',xy=(X+3.35,0.35+3*0.48),xytext=(X+3.35,0.35+10*0.48),arrowprops=dict(arrowstyle='<->',color=RED,lw=2))
ax.text(X+3.5,0.35+6.5*0.48,'4층 이상\n10층 이하',color=RED,fontsize=9,fontweight='bold',va='center')
f.savefig('p1.png'); plt.close(f)
# P2
f,ax=fig(); Y=7.85
box(ax,Y,4.3,4.1,1.0,'구조대 또는 성능인증 없는\n다수인피난장비 설치(예정)','#ffffff',fs=7.5)
box(ax,Y,2.4,1.9,0.9,'착공 전','#e3f2e5',fs=7.5); box(ax,Y+2.2,2.4,1.9,0.9,'착공 후\n설치 현저히 곤란','#fdecea',fs=7)
box(ax,Y,0.6,1.9,0.9,'적합 기구로\n변경','#e3f2e5',fs=7); box(ax,Y+2.2,0.6,1.9,0.9,'심의로 대체\n피난기구 선정','#fdecea',fs=7)
for x in (Y+0.95,Y+3.15):
    ax.annotate('',xy=(x,3.35),xytext=(x,4.25),arrowprops=dict(arrowstyle='->',color=NAVY,lw=1.2))
    ax.annotate('',xy=(x,1.55),xytext=(x,2.35),arrowprops=dict(arrowstyle='->',color=NAVY,lw=1.2))
f.savefig('p2.png'); plt.close(f)
# P3
f,ax=fig(); fh=0.8; building(ax,X,n=6,fh=fh,hl=(4,6))
for x,fl in ((X+0.2,4),(X+1.6,6)):
    y=0.35+(fl-1)*fh
    ax.add_patch(Rectangle((x,y+0.1),0.9,0.6,fc='#c7ccd3',ec=NAVY,lw=1.2)); ax.text(x+0.45,y+0.4,'보관실',ha='center',va='center',fontsize=6,color=NAVY)
    ax.add_patch(Rectangle((x+0.95,y-0.45),0.5,0.45,fc='#ffd54f',ec='#8d6e00',lw=1))
    ax.annotate('',xy=(x+1.2,0.3),xytext=(x+1.2,y-0.5),arrowprops=dict(arrowstyle='->',color=RED,lw=1.4,ls='--'))
ax.text(X+3.3,3.4,'탑승기\n하강경로\n중첩 금지\n(2.1.3.8.5)',color=RED,fontsize=7.5,fontweight='bold')
f.savefig('p3.png'); plt.close(f)
# P4
f,ax=fig()
for i,(t,c) in enumerate([('구조대 *','#fdecea'),('피난교','#e3f2e5'),('다수인피난장비','#e3f2e5'),('승강식 피난기','#e3f2e5')]):
    box(ax,X-0.2,4.7-i*1.05,4.4,0.75,t,c)
ax.text(X-0.2,0.25,'* 장애인 관련 시설로서 스스로 피난이 불가한\n  자가 있어 2.1.2.4로 추가 설치하는 경우에 한함',fontsize=6,color=NAVY)
f.savefig('p4.png'); plt.close(f)
