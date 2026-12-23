# 그림 1: 감리원 배치기간·감리결과보고서 제출 시점 — 지침(2020. 8.) vs 현행 시행규칙
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
fp='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'; fb='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
fm.fontManager.addfont(fp); fm.fontManager.addfont(fb)
plt.rcParams['font.family']='Noto Sans CJK JP'
NAVY='#1f3a5f'; RED='#c62828'; GRAY='#9aa5b1'; LG='#e8edf2'; GRN='#2e7d32'
fig,ax=plt.subplots(figsize=(12,6.6),dpi=150); ax.set_xlim(0,100); ax.set_ylim(-2,66); ax.axis('off')
# 공통 이정표(예시 간격)
X={'start':12,'done':47,'apply':55,'comp':63,'use':80}
def ms(y,keys):
    for k,t in keys:
        ax.plot([X[k],X[k]],[y-1.6,y+1.6],color=NAVY,lw=1.6)
        ax.text(X[k],y-3.6,t,ha='center',va='top',fontsize=9.5,color=NAVY)
def bar(y,x0,x1,col,txt,tc='white'):
    ax.add_patch(FancyBboxPatch((x0,y+1.9),x1-x0,3.4,boxstyle='round,pad=0,rounding_size=0.6',fc=col,ec='none'))
    ax.text((x0+x1)/2,y+3.6,txt,ha='center',va='center',fontsize=10,color=tc,fontweight='bold')
def note(y,x,t):
    ax.plot([x],[y],marker='D',color=GRN,ms=9,zorder=5)
    ax.text(98,y+7.2,t,ha='right',va='center',fontsize=9.5,color=GRN,fontweight='bold')
def row(y,title,sub):
    ax.add_patch(FancyBboxPatch((0.5,y-7.6),99,16.6,boxstyle='round,pad=0,rounding_size=1',fc=LG,ec='none'))
    ax.text(1.5,y+7.2,title,fontsize=12,fontweight='bold',color=NAVY,va='center')
    ax.text(1.5,y+4.6,sub,fontsize=9,color='#4a5560',va='center')
    ax.plot([X['start']-4,92],[y,y],color=NAVY,lw=2)
# ① 지침 전(지침이 지적한 운영 실태)
y=52; row(y,'① 지침 전 (지침 1쪽 실태)','')
bar(y,X['start'],X['comp'],GRAY,'소방기술자·감리자 배치기간')
bar(y,X['comp'],X['use'],RED,'책임소재 불명확')
ms(y,[('start','착공(감리) 신고'),('comp','완공검사증명서'),('use','건축물 사용승인')])
ax.text(98,y+7.2,'완공~사용승인 평균 34.3일 · 최장 619일(지침 인용)',ha='right',fontsize=9.5,color=RED,va='center')
# ② 지침(2020. 8. 17.~)
y=32; row(y,'② 지침 (2020. 8. 17. 시행)','')
bar(y,X['start'],X['use'],RED,'감리자 배치기간 — 사용승인일까지 연장(관계인 선택, 권장)')
ms(y,[('start','착공(감리) 신고'),('apply','사용승인 신청'),('comp','완공검사'),('use','사용승인 → 감리철수 보고')])
note(y,X['apply'],'◆ 감리결과보고서에 사용승인 신청 접수 증빙 사본 첨부')
# ③ 현행 시행규칙
y=12; row(y,'③ 현행 시행규칙 (국가법령정보센터 확인)','')
bar(y,X['start']+3,X['comp'],NAVY,'상주감리 배치: 배관 설치·매립 때 ~ 완공검사증명서 발급(제16조)')
ms(y,[('start','착공'),('done','공사 완료'),('comp','완공검사증명서'),('use','사용승인')])
note(y,X['done'],'◆ 제19조제4호: 사용승인 신청 증빙 서류 1부 첨부 → 공사 완료 후 7일 이내 보고(2021. 6. 10. 개정)')
ax.text(99,-1.8,'비축척 개념도 · 막대 길이는 예시(기간 비율 아님) · 별표 3(일반 공사감리기간)은 생략 · 설치 적합 판정용 도면이 아님',ha='right',fontsize=8.5,color='#5f6b77')
plt.savefig('fig1.png',bbox_inches='tight',facecolor='white'); print('ok')
