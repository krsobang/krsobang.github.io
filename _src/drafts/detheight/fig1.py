import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
fp=[f for f in fm.findSystemFonts() if 'NotoSansCJK' in f and 'Regular' in f]
fb=[f for f in fm.findSystemFonts() if 'NotoSansCJK' in f and 'Bold' in f]
for f in fp+fb: fm.fontManager.addfont(f)
plt.rcParams['font.family']=fm.FontProperties(fname=(fp or fb)[0]).get_name()
cols=['4 m 미만','4 m 이상\n8 m 미만','8 m 이상\n15 m 미만','15 m 이상\n20 m 미만','20 m 이상']
O='설치 가능'
rows=[('차동식 스포트형',[O,O,'','','']),
('차동식 분포형',[O,O,O,'','']),
('보상식 스포트형',[O,O,'','','']),
('정온식(스포트형·감지선형)',[O,'특종·1종','','','']),
('이온화식',[O,'1종·2종','1종·2종','1종','']),
('광전식 스포트형',[O,'1종·2종','1종·2종','1종','']),
('광전식 분리형·공기흡입형',[O,'1종·2종','1종·2종','1종','아날로그방식']),
('열복합형',[O,O,'','','']),
('연기복합형',[O,O,O,O,'']),
('열연기복합형',[O,O,'','','']),
('불꽃감지기',[O,O,O,O,O])]
fig,ax=plt.subplots(figsize=(13,8.2),dpi=150)
ax.set_xlim(0,7.6);ax.set_ylim(len(rows)+2.2,-0.3);ax.axis('off')
x0=2.6;cw=1.0
ax.text(0.05,0.35,'감지기 종류',fontsize=13,weight='bold',va='center')
for j,c in enumerate(cols):
    ax.add_patch(plt.Rectangle((x0+j*cw,-0.2),cw,1.1,color='#1f3150'))
    ax.text(x0+j*cw+cw/2,0.35,c,color='white',ha='center',va='center',fontsize=12,weight='bold')
for i,(n,v) in enumerate(rows):
    y=1+i
    ax.add_patch(plt.Rectangle((0,y-0.05),x0+5*cw,1,color='#f3f5f8' if i%2 else 'white',zorder=0))
    ax.text(0.05,y+0.45,n,fontsize=12.5,va='center')
    for j,t in enumerate(v):
        cx=x0+j*cw+cw/2
        if t==O:
            ax.add_patch(plt.Rectangle((x0+j*cw+0.06,y+0.08),cw-0.12,0.74,color='#cfe3f7'));ax.text(cx,y+0.45,'○',ha='center',va='center',fontsize=15,color='#1f5fa8',weight='bold')
        elif t:
            ax.add_patch(plt.Rectangle((x0+j*cw+0.06,y+0.08),cw-0.12,0.74,color='#ffe9b8'));ax.text(cx,y+0.45,t,ha='center',va='center',fontsize=11.5,color='#8a4b00',weight='bold')
        else:
            ax.text(cx,y+0.45,'—',ha='center',va='center',fontsize=12,color='#b0b8c2')
yb=len(rows)+1.45
ax.text(0.05,yb,'○ 표 2.4.1에 종류만 있음(종별 표시 없음)   노란 칸: 표에 적힌 종별·방식만   — 표에 없음',fontsize=11,color='#333')
ax.text(0.05,yb+0.45,'NFTC 203 표 2.4.1을 감지기 종류별로 다시 배열한 표 · 비고 1: 별도 형식승인 받은 경우 성능인정 범위 내 사용 가능 · 비고 2: 20 m 이상 광전식 아날로그는 공칭감지농도 하한값 감광율 5 %/m 미만',fontsize=9.5,color='#555')
plt.title('그림 1. 부착 높이별로 쓸 수 있는 감지기 (NFTC 203 표 2.4.1 재배열)',fontsize=15,weight='bold',loc='left')
plt.savefig('fig1.png',bbox_inches='tight',facecolor='white')
