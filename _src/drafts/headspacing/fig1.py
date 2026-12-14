import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import math
plt.rcParams['font.family']='Noto Sans CJK JP'
cases=[(2.1,'(가) 기본 2.1 m 이하','2.7.3 본문'),(1.7,'(나) 무대부·특수가연물 1.7 m 이하','2.7.3.1'),(2.3,'(다) 내화구조 2.3 m 이하','2.7.3.2 · 전기차 충전구역 제외')]
fig,axs=plt.subplots(1,3,figsize=(17,6.0),dpi=150)
for ax,(R,t,ref) in zip(axs,cases):
    S=R*math.sqrt(2); a=S/2
    Wx,Wy=3*S,2*S
    ax.set_xlim(-2.6,Wx+1.2); ax.set_ylim(-2.5,Wy+1.3); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Rectangle((0,0),Wx,Wy,fill=False,lw=2.4,ec='#1f3150'))
    for i in range(3):
        for j in range(2):
            cx,cy=a+i*S,a+j*S
            ax.add_patch(Circle((cx,cy),R,fc='#2f8be6',alpha=0.08,ec='#2f8be6',lw=0.8))
            ax.plot(cx,cy,'o',ms=7,color='#c00000')
    # 대표 헤드 하나의 반경과 담당 칸
    cx,cy=a+S,a
    ax.add_patch(Rectangle((cx-a,cy-a),S,S,fc='#ffe234',alpha=0.45,ec='#b58900',lw=1.2))
    ax.annotate('',xy=(cx+a,cy+a),xytext=(cx,cy),arrowprops=dict(arrowstyle='->',color='#c00000',lw=2))
    ax.text(cx+a*0.15,cy+a*0.75,f'R = {R} m',color='#c00000',fontsize=12,fontweight='bold',rotation=45)
    # 벽 모서리 확인
    ax.annotate('',xy=(0,0),xytext=(a,a),arrowprops=dict(arrowstyle='->',color='#c00000',lw=1.4,ls='--'))
    ax.text(-0.15,a*1.25,'벽 모서리도\n"각 부분"',fontsize=10,color='#c00000',va='bottom',ha='right')
    # 간격 치수
    ax.annotate('',xy=(a,-1.0),xytext=(a+S,-1.0),arrowprops=dict(arrowstyle='<->',color='#1f3150',lw=1.4))
    ax.text(a+S/2,-1.45,f'헤드 간격 S = R×√2 ≈ {S:.2f} m (정방형 배치 시, 계산값)',ha='center',va='top',fontsize=10.5,color='#1f3150')
    ax.annotate('',xy=(0,-2.1),xytext=(a,-2.1),arrowprops=dict(arrowstyle='<->',color='#1f3150',lw=1.2))
    ax.text(a+0.15,-2.1,f'벽~헤드 ≤ S/2 ≈ {a:.2f} m',va='center',fontsize=10,color='#1f3150')
    ax.text(Wx/2,Wy+1.0,t,ha='center',fontsize=14.5,fontweight='bold',color='#1f3150')
    ax.text(Wx/2,Wy+0.45,ref,ha='center',fontsize=11,color='#555')
fig.text(0.5,0.035,'● 헤드(평면 위치)   파란 원: 수평거리 R 범위   노란 칸: 헤드 하나가 맡는 정사각형(대각선 절반 = R)',ha='center',fontsize=11.5,color='#333')
fig.text(0.5,0.005,'비축척 개념도 · 정방형 배치는 설명용 예시(원문에 배치 형태 규정 없음) · S = R×√2는 기하 계산값이며 원문 수치 아님 · 설치 적합 판정용 도면이 아님',ha='center',fontsize=10.5,color='#777')
plt.subplots_adjust(left=0.01,right=0.99,top=0.97,bottom=0.08,wspace=0.06)
plt.savefig('fig1.png',facecolor='white')
