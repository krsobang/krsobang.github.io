# 그림: 별표 1 Ss–Cp(원문 값) + 직선보간 예시 + 별표 3 대조 예시
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in ['/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc']: fm.fontManager.addfont(f)
plt.rcParams['font.family']='Noto Sans CJK JP'
NAVY='#1f3a5f'; RED='#c62828'; GRY='#7d8a97'
ss=[0.33,0.40,0.50,0.60,0.70,0.80,0.90,0.95,1.00]; cp=[0.35,0.38,0.40,0.42,0.42,0.44,0.48,0.50,0.51]
def interp(x):
    for i in range(len(ss)-1):
        if ss[i]<=x<=ss[i+1]: return cp[i]+(cp[i+1]-cp[i])*(x-ss[i])/(ss[i+1]-ss[i])
ex=0.55; cpe=round(interp(ex),3)
fig,ax=plt.subplots(figsize=(12,6.4),dpi=150)
ax.plot([0.25,0.33],[0.35,0.35],color=NAVY,lw=2.4,ls=(0,(4,2)))
ax.plot(ss,cp,'-o',color=NAVY,lw=2.4,ms=8,mfc='white',mew=2)
for x,y in zip(ss,cp): ax.annotate(f'{y:.2f}',(x,y),xytext=(0,10),textcoords='offset points',ha='center',fontsize=11,color=NAVY,fontweight='bold')
ax.axhline(0.5,color=RED,lw=1.2,ls='--'); ax.text(0.26,0.503,'Cp 0.5 — 제10조제1항제9호 라목(행가 150 mm 버팀대 생략 조건: Cp 0.5 이하)',color=RED,fontsize=10,va='bottom')
ax.plot([ex,ex],[0.33,cpe],color='#2e7d32',lw=1.4,ls=':'); ax.plot([0.25,ex],[cpe,cpe],color='#2e7d32',lw=1.4,ls=':')
ax.plot(ex,cpe,'s',color='#2e7d32',ms=9)
ax.annotate(f'예시(가정) Ss = {ex:.2f}\n→ 0.50과 0.60 사이 직선보간\nCp = 0.40 + (0.42 − 0.40) × 0.5 = {cpe:.2f}',(ex,cpe),xytext=(70,-95),textcoords='offset points',fontsize=11,color='#2e7d32',
            arrowprops=dict(arrowstyle='->',color='#2e7d32'),bbox=dict(boxstyle='round',fc='white',ec='#2e7d32'))
ax.set_xlim(0.25,1.05); ax.set_ylim(0.33,0.55)
ax.set_xlabel('단주기 응답지수 Ss  (Ss = 2.5 × S)',fontsize=12); ax.set_ylabel('소화배관의 지진계수 Cp',fontsize=12)
ax.set_title('별표 1 단주기 응답지수별 소화배관의 지진계수 — 원문 값(점)과 직선보간(별표 1 비고 1)',fontsize=13.5,color=NAVY,fontweight='bold',loc='left')
ax.grid(alpha=.3)
fig.text(0.07,-0.02,'Ss 0.33 이하는 0.35(점선). Ss 1.00 초과 값은 별표 1에 없음. 녹색 Ss 값은 계산 방법을 보이기 위한 가정이며 특정 지역 값이 아님. 원문: 소방청고시 제2026-1호 별표 1(국가법령정보센터, 2027. 1. 1. 확인)',fontsize=8.8,color='#5b6671')
plt.savefig('fig1.png',bbox_inches='tight',facecolor='white')
# 예시 계산
lim=3842  # 별표 3 1. KSD3507 100 mm, 횡방향 간격 12 m
print('Cp',cpe,'Wp_max',lim/cpe)
