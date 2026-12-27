# 그림 1: 혼합장치 5방식 계통 개념도 — NFTC 105 1.7.1.21~1.7.1.24·1.7.1.29, 2.6.1 (비축척)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon
fp='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'; fb='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
fm.fontManager.addfont(fp); fm.fontManager.addfont(fb)
plt.rcParams['font.family']='Noto Sans CJK JP'
NAVY='#1f3a5f'; RED='#c62828'; WAT='#1e6fb8'; FOAM='#d9822b'; GRAY='#6b7783'; LG='#f3f5f8'
fig,axs=plt.subplots(2,3,figsize=(16,9.6),dpi=150)
def base(ax,title,desc):
    ax.set_xlim(0,100); ax.set_ylim(0,70); ax.axis('off')
    ax.add_patch(FancyBboxPatch((0.5,0.5),99,69,boxstyle='round,pad=0,rounding_size=2',fc=LG,ec='#c9d1da',lw=1.2))
    ax.text(3,66,title,fontsize=14,fontweight='bold',color=NAVY,va='top')
    ax.text(3,7.5,desc,fontsize=8.6,color='#33404d',va='top',linespacing=1.4)
def line(ax,pts,c=WAT,lw=3.2,arrow=True):
    xs,ys=zip(*pts); ax.plot(xs,ys,color=c,lw=lw,solid_capstyle='round',zorder=2)
    if arrow:
        (x0,y0),(x1,y1)=pts[-2],pts[-1]
        ax.annotate('',xy=(x1,y1),xytext=(x0+(x1-x0)*.6,y0+(y1-y0)*.6),arrowprops=dict(arrowstyle='-|>',color=c,lw=2,mutation_scale=16),zorder=3)
def pump(ax,x,y,t='펌프'):
    ax.add_patch(Circle((x,y),5,fc='white',ec=NAVY,lw=2,zorder=4)); ax.add_patch(Polygon([[x-2.6,y-3],[x-2.6,y+3],[x+3.4,y]],fc=NAVY,zorder=5))
    ax.text(x,y-7.6,t,fontsize=9.5,ha='center',va='top',color=NAVY,fontweight='bold')
def tank(ax,x,y,t='포 소화약제\n저장탱크'):
    ax.add_patch(FancyBboxPatch((x-6,y-7),12,14,boxstyle='round,pad=0,rounding_size=2',fc='#fbe3c8',ec=FOAM,lw=2,zorder=4))
    ax.text(x,y,t,fontsize=8.3,ha='center',va='center',color='#7a4310',zorder=5,linespacing=1.2)
def venturi(ax,x,y,t='벤추리관',c=RED):
    ax.add_patch(Polygon([[x-5,y+2.6],[x,y+1],[x+5,y+2.6],[x+5,y-2.6],[x,y-1],[x-5,y-2.6]],fc='white',ec=c,lw=2,zorder=4))
    ax.text(x,y-4.2,t,fontsize=8.8,ha='center',va='top',color=c,fontweight='bold')
def nozzle(ax,x,y):
    ax.add_patch(Polygon([[x,y-2.4],[x,y+2.4],[x+6,y+4.5],[x+6,y-4.5]],fc='#dfe7ef',ec=NAVY,lw=1.6,zorder=4))
    ax.text(x+3,y-6.6,'발포기·방출구',fontsize=8.5,ha='center',va='top',color=NAVY)
def note(ax,x,y,t,c=GRAY): ax.text(x,y,t,fontsize=8.2,ha='center',va='center',color=c)
# ① 펌프 프로포셔너
ax=axs[0,0]; base(ax,'① 펌프 프로포셔너방식','펌프 토출관과 흡입관 사이 배관 도중의 흡입기에 토출수 일부를 보내고,\n농도 조정밸브로 조정한 약제를 저장탱크에서 펌프 흡입 측으로 보내 혼합 (1.7.1.21)')
line(ax,[(5,50),(24,50)]); pump(ax,30,50,''); ax.text(30,56.5,'펌프',fontsize=9.5,ha='center',color=NAVY,fontweight='bold')
line(ax,[(35,50),(80,50)],FOAM); nozzle(ax,82,50)
line(ax,[(45,50),(45,32),(36,32)],WAT,2.2); venturi(ax,30,32,'흡입기'); line(ax,[(24,32),(18,32),(18,50)],FOAM,2.2)
tank(ax,66,24); line(ax,[(60,24),(42,24)],FOAM,1.8); line(ax,[(42,24),(42,26),(35,30.5)],FOAM,1.8)
ax.text(51,20,'농도 조정밸브 경유',fontsize=7.8,color=FOAM,ha='center')
note(ax,11,54,'흡입 측'); note(ax,62,54,'토출 측 (포수용액)')
# ② 프레셔 프로포셔너
ax=axs[0,1]; base(ax,'② 프레셔 프로포셔너방식','펌프와 발포기 중간의 벤추리관 작용과 펌프 가압수가 저장탱크에\n주는 압력으로 약제를 흡입·혼합 (1.7.1.22)')
line(ax,[(5,32),(15,32)]); pump(ax,20,32); line(ax,[(25,32),(50,32)]); venturi(ax,55,32); line(ax,[(60,32),(80,32)],FOAM); nozzle(ax,82,32)
tank(ax,55,52); line(ax,[(38,32),(38,52),(49,52)],WAT,2.2); line(ax,[(58,45),(58,34.5)],FOAM,2.2)
note(ax,36,56,'가압수가 탱크에 압력',WAT)
# ③ 라인 프로포셔너
ax=axs[0,2]; base(ax,'③ 라인 프로포셔너방식','펌프와 발포기 중간의 벤추리관의 벤추리 작용으로만\n약제를 흡입·혼합 (1.7.1.23)')
line(ax,[(5,32),(15,32)]); pump(ax,20,32); line(ax,[(25,32),(50,32)]); venturi(ax,55,32); line(ax,[(60,32),(80,32)],FOAM); nozzle(ax,82,32)
tank(ax,55,52); line(ax,[(55,45),(55,35)],FOAM,2.2); note(ax,74,52,'탱크 가압 없음',GRAY)
# ④ 프레셔사이드 프로포셔너
ax=axs[1,0]; base(ax,'④ 프레셔사이드 프로포셔너방식','펌프의 토출관에 압입기를 설치하여 약제 압입용 펌프로\n약제를 압입시켜 혼합 (1.7.1.24)')
line(ax,[(5,32),(15,32)]); pump(ax,20,32); line(ax,[(25,32),(50,32)]); venturi(ax,55,32,'압입기'); line(ax,[(60,32),(80,32)],FOAM); nozzle(ax,82,32)
tank(ax,22,48); line(ax,[(28,48),(36,48)],FOAM,2.2); pump(ax,41,48,''); ax.text(41,55,'약제 압입용 펌프',fontsize=8.5,ha='center',color=FOAM,fontweight='bold')
line(ax,[(46,48),(55,48),(55,35)],FOAM,2.2)
# ⑤ 압축공기포 믹싱챔버
ax=axs[1,1]; base(ax,'⑤ 압축공기포 믹싱챔버방식','물, 포 소화약제 및 공기를 믹싱챔버로 강제 주입시켜\n챔버 내에서 포수용액을 생성한 후 포를 방사 (1.7.1.29)')
ax.add_patch(FancyBboxPatch((44,24),16,18,boxstyle='round,pad=0,rounding_size=2',fc='white',ec=RED,lw=2.2,zorder=4)); ax.text(52,33,'믹싱\n챔버',fontsize=10,ha='center',va='center',color=RED,fontweight='bold',zorder=5)
line(ax,[(8,50),(30,50),(44,38)],WAT,2.4); ax.text(8,53,'물',fontsize=9,color=WAT,fontweight='bold')
line(ax,[(8,33),(44,33)],FOAM,2.4); ax.text(8,36,'포 소화약제',fontsize=9,color=FOAM,fontweight='bold')
line(ax,[(8,16),(30,16),(44,28)],GRAY,2.4); ax.text(8,19,'압축공기(압축질소)',fontsize=9,color=GRAY,fontweight='bold')
line(ax,[(60,33),(80,33)],FOAM); nozzle(ax,82,33)
# ⑥ 공통
ax=axs[1,2]; base(ax,'공통 — 2.6.1 · 2.5.1','')
txt=('· 혼합장치는 약제 사용농도에 맞는 수용액으로\n  혼합할 수 있도록 ①~⑤ 중 하나로\n· 법 제40조에 따라 제품검사에 합격한 것\n\n'
     '· 저장탱크는 혼합장치와 배관 등으로 연결 (2.5.1)\n· 압력이 가해지거나 상시 가압 → 압력계\n· 저장량 확인용 액면계 또는 계량봉\n· 가압식이 아닌 탱크 → 글라스게이지')
ax.text(5,57,txt,fontsize=10.2,color='#22303c',va='top',linespacing=1.6)
fig.text(.5,.012,'비축척 계통 개념도 — 기기 모양·배관 배치는 원문 정의 문구를 그림으로 옮긴 예시이며, 밸브·스트레이너·체크밸브 등은 생략했습니다. 설치 적합 판정용 도면이 아닙니다.',ha='center',fontsize=9.5,color=GRAY)
plt.subplots_adjust(left=.01,right=.99,top=.99,bottom=.045,wspace=.04,hspace=.06)
plt.savefig('fig1.png')
