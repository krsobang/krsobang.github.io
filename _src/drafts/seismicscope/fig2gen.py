# 그림 3: 내진설계 기준 적용 여부 판단 순서 — 법 제7조·영 제8조·지진화산령 제10조·기준 제2조·제19조
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
fp='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'; fb='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
fm.fontManager.addfont(fp); fm.fontManager.addfont(fb)
plt.rcParams['font.family']='Noto Sans CJK JP'
NAVY='#1f3a5f'; RED='#c62828'; GRAY='#7d8a97'; LG='#eef2f6'; GRN='#2e7d32'
fig,ax=plt.subplots(figsize=(12,11),dpi=150); ax.set_xlim(0,100); ax.set_ylim(0,112); ax.axis('off')
def box(x,y,w,h,t,s,fc=LG,ec=NAVY,tc=NAVY):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=1.2',fc=fc,ec=ec,lw=1.6))
    ax.text(x+1.6,y+h-2.4,t,fontsize=12.5,fontweight='bold',color=tc,va='top')
    ax.text(x+1.6,y+h-6.4,s,fontsize=9.6,color='#33404d',va='top',linespacing=1.45)
def arrow(x0,y0,x1,y1,c=NAVY,t=None,tx=0,ty=0):
    ax.annotate('',xy=(x1,y1),xytext=(x0,y0),arrowprops=dict(arrowstyle='-|>',color=c,lw=1.8,mutation_scale=16))
    if t: ax.text((x0+x1)/2+tx,(y0+y1)/2+ty,t,fontsize=10,color=c,fontweight='bold',ha='center',va='center')
X0,W=2,62
steps=[
 ("① 대상 건축물인가 — 영 제8조제1항","「건축법」 제2조제1항제2호의 건축물로서\n「지진ㆍ화산재해대책법 시행령」 제10조제1항 각 호의 시설\n· 제1호: 「건축법 시행령」 제32조제2항 각 호(2층 이상, 연면적 200 ㎡ 이상*, 높이 13 m 이상,\n  처마높이 9 m 이상, 기둥 사이 10 m 이상, 중요도 높은 건축물, 단독·공동주택 등)\n· 그 밖의 호: 학교시설(교사·체육관 등), 종합병원·병원·요양병원, 물류터미널, 도시철도 역사 등",22),
 ("② 대상 설비인가 — 영 제8조제2항","옥내소화전설비 · 스프링클러설비 · 물분무등소화설비",10.5),
 ("③ 제외 배관인가 — 기준 제2조제1항 단서","각 설비의 성능시험배관, 지중매설배관, 배수배관 등은 제외",10.5),
 ("④ 특수 구조로 별도 설계하는가 — 제2조제2항","특별한 조사ㆍ연구로 설계: 근거 명시 + 중앙소방기술심의위원회 심의\n→ 이 기준을 따르지 않을 수 있음",13.5),
 ("⑤ 기존 건축물 증축ㆍ개축ㆍ대수선ㆍ용도변경인가 — 제19조","내진설계 공사가 현저하게 곤란하다고 인정되면 소방본부장ㆍ소방서장이\n기능ㆍ사용에 지장이 없는 범위에서 기준 일부를 적용하지 않을 수 있음",13.5),
]
y=110; tops=[]
for i,(t,s,h) in enumerate(steps):
    y0=y-h; box(X0,y0,W,h,t,s); tops.append((y0,y)); y=y0-4.2
# 아래로 이어지는 화살표
for i in range(len(tops)-1):
    arrow(X0+W/2,tops[i][0],X0+W/2,tops[i+1][1]+.2,t='예' if i<2 else ('아니오' if i==2 else '아니오'),tx=3.2)
# 오른쪽 결과 상자
RX=70; RW=28
def res(yc,t,s,c):
    box(RX,yc-4.6,RW,9.2,t,s,fc='#ffffff',ec=c,tc=c)
y1=(tops[0][0]+tops[0][1])/2; res(y1,'대상 아님','영 제8조 범위 밖',GRAY); arrow(X0+W,y1,RX,y1,GRAY,'아니오',ty=1.8)
y2=(tops[1][0]+tops[1][1])/2; res(y2,'대상 아님','예: 자동화재탐지설비 단독',GRAY); arrow(X0+W,y2,RX,y2,GRAY,'아니오',ty=1.8)
y3=(tops[2][0]+tops[2][1])/2; res(y3,'그 배관은 제외','나머지 배관·기기는 적용',RED); arrow(X0+W,y3,RX,y3,RED,'예',ty=1.8)
y4=(tops[3][0]+tops[3][1])/2; res(y4,'심의 결과에 따름','근거·심의 자료 보관',NAVY); arrow(X0+W,y4,RX,y4,NAVY,'예',ty=1.8)
y5=(tops[4][0]+tops[4][1])/2; res(y5,'일부 미적용 가능','소방본부장ㆍ소방서장 인정',NAVY); arrow(X0+W,y5,RX,y5,NAVY,'예',ty=1.8)
yb=tops[4][0]-4.2; box(X0,yb-10.5,W,10.5,'⑥ 기준 전체 적용','제3조의2~제18조(수원·가압송수장치·배관·버팀대·제어반등·비상전원 등)',fc='#fdecea',ec=RED,tc=RED)
arrow(X0+W/2,tops[4][0],X0+W/2,yb+.2,t='아니오',tx=3.2)
ax.text(1,1.2,'* 연면적 200 ㎡ 기준(제2호)은 창고, 축사, 작물 재배사 제외 — 다른 호(층수·높이 등)에 해당하면 대상.   비축척 도식 · 조문 요지, 원문은 국가법령정보센터(2026. 12. 25. 확인)',fontsize=8.6,color='#5b6671')
plt.savefig('fig2.png',bbox_inches='tight',facecolor='white'); print('ok')
