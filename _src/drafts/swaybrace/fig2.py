import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, Polygon
fp=[f for f in fm.findSystemFonts() if 'NotoSansCJK' in f and 'Bold' in f] or [f for f in fm.findSystemFonts() if 'NotoSansCJK' in f]
fm.fontManager.addfont(fp[0]); plt.rcParams['font.family']=fm.FontProperties(fname=fp[0]).get_name()
R='#c00000';N='#1f3150';PC='#d84a3c';YEL='#d9a21b';BLU='#2f6fc0'
fig,(a,b)=plt.subplots(1,2,figsize=(18,10),dpi=125,gridspec_kw={'width_ratios':[1.55,1]})
def hp(ax,x0,x1,y): ax.add_patch(Rectangle((x0,y-.9),x1-x0,1.8,fc=PC,ec='#7a1d16',lw=1.2))
def lat(ax,x,y): ax.plot([x,x],[y-5,y+5],color=YEL,lw=5,solid_capstyle='butt'); ax.plot([x-1.2,x+1.2],[y+5,y+5],color=YEL,lw=5)
def lon(ax,x,y): ax.plot([x,x+6],[y,y],color=BLU,lw=5); ax.plot([x+6,x+6],[y-1.3,y+1.3],color=BLU,lw=5)
def dim(ax,x0,x1,y,t,c=R):
    ax.annotate('',xy=(x0,y),xytext=(x1,y),arrowprops=dict(arrowstyle='<->',color=c,lw=1.8)); ax.text((x0+x1)/2,y-3.2,t,color=c,fontsize=13,ha='center')
a.set_xlim(0,120);a.set_ylim(0,90);a.axis('off')
a.set_title('(가) 평면으로 본 수평직선배관 — 최소 개수와 간격 (제9조제1항제6호, 제10조)',fontsize=18,color=N,pad=12)
# 긴 배관
y=70;hp(a,5,115,y);a.plot([5,5],[y-3,y+3],color='k',lw=2);a.plot([115,115],[y-3,y+3],color='k',lw=2)
lat(a,17,y);lat(a,103,y);lon(a,58,y)
dim(a,5,17,y-9,'1.8 m 이하');dim(a,17,103,y-9,'12 m 이하 (중심선 기준)');dim(a,103,115,y-9,'1.8 m 이하')
a.text(5,y+9,'하나의 수평직선배관: 횡방향 2개 이상 + 종방향 1개 이상 (단부 = 방향 전환·끝나는 지점)',fontsize=13,color=N)
a.text(5,y-17,'종방향: 간격 24 m 이하, 마지막 버팀대~단부 12 m 이하 → 이 그림 길이에서는 1개로 충족',fontsize=13,color=BLU)
# 짧은 배관 6 m 미만
y=35;hp(a,5,45,y);a.plot([5,5],[y-3,y+3],color='k',lw=2);a.plot([45,45],[y-3,y+3],color='k',lw=2)
lat(a,13,y);lon(a,30,y);dim(a,5,45,y-9,'영향구역 내 배관 길이 6 m 미만')
a.text(5,y+9,'6 m 미만이면 횡방향·종방향 각 1개 가능 (제9조제1항제6호 단서)',fontsize=13,color=N)
# 방향전환 겸용
hp(a,62,100,y);a.add_patch(Rectangle((99.1,y-.9),1.8,-14,fc=PC,ec='#7a1d16',lw=1.2))
lat(a,94,y);dim(a,94,100,y+12,'600 mm 이내')
a.text(62,y-22,'방향전환 600 mm 이내의 횡방향 버팀대는\n인접배관(그림의 세로 배관)의 종방향 버팀대로 겸용 가능',fontsize=13,color=N)
a.text(62,y-28.5,'(구경이 다르면 큰 배관에 설치 — 제10조제1항제6호)',fontsize=12,color='#555')
a.plot([5,9],[6,6],color=YEL,lw=5);a.text(10,5,'횡방향 버팀대',fontsize=13,va='center')
a.plot([40,46],[6,6],color=BLU,lw=5);a.text(47,5,'종방향 버팀대',fontsize=13,va='center')
# (나) 행가 150 mm
b.set_xlim(0,80);b.set_ylim(0,90);b.axis('off')
b.set_title('(나) 횡방향 버팀대 생략 — 짧은 행가 (제10조제1항제9호)',fontsize=18,color=N,pad=12)
b.add_patch(Rectangle((5,72),70,8,fc='#c9ced6',ec='#555',hatch='//'));b.text(7,82,'건축물 구조부재(슬래브)',fontsize=12,color='#333')
for x,L in [(32,9),(50,9),(68,9)]:
    b.plot([x,x],[72,72-L],color='#555',lw=2.5)
b.add_patch(Rectangle((5,61.2),70,2.8,fc=PC,ec='#7a1d16'))
b.annotate('',xy=(10,72),xytext=(10,64),arrowprops=dict(arrowstyle='<->',color=R,lw=1.8));b.text(11.5,67.5,'150 mm 이내',color=R,fontsize=13)
b.text(14,57,'고정점 → 배관 상단 거리',fontsize=12,color='#555')
txt=['가. 구조부재 고정점~배관 상단 150 mm 이내','나. 모든 행가의 75 % 이상이 가목 만족','다. 연속한 행가가 가목을 연속하여 초과 않음','라. 지진계수(Cp) 0.5 이하','마. 수평주행배관 150 mm 이하, 교차배관 100 mm 이하','바. 행가는 NFTC 103 2.5.13에 따라 설치']
for i,t in enumerate(txt): b.text(5,46-i*6.2,t,fontsize=13.5,color=N)
b.text(5,6,'→ 가~바를 모두 만족할 때만 교차배관·수평주행배관의\n   횡방향 버팀대를 설치하지 않을 수 있음',fontsize=13.5,color=R)
fig.text(0.02,0.015,'AI(Claude) 작성 비축척 개념도 — 배관 길이·버팀대 위치는 예시이고, 버팀대 기호는 평면 표시용입니다. 실제 개수·간격은 별표 3 영향구역 최대허용하중 검토 결과와 함께 정해집니다.\n출처: 소방시설의 내진설계 기준(소방청고시 제2026-1호) 원문, 2026. 12. 3. 확인.',fontsize=12,color='#555')
plt.subplots_adjust(left=.02,right=.98,top=.92,bottom=.07,wspace=.05)
plt.savefig('fig2.png',facecolor='white')
