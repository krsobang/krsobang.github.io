# 그림: 수평지진하중 계산 순서(조문 흐름) + 별표 3 대조 예시
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
for f in ['/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc']: fm.fontManager.addfont(f)
plt.rcParams['font.family']='Noto Sans CJK JP'
NAVY='#1f3a5f'; RED='#c62828'; LG='#eef2f6'; GRN='#2e7d32'
fig,ax=plt.subplots(figsize=(12,9.4),dpi=150); ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis('off')
def box(y,h,t,s,ec=NAVY,fc=LG):
    ax.add_patch(FancyBboxPatch((2,y),96,h,boxstyle='round,pad=0,rounding_size=1.2',fc=fc,ec=ec,lw=1.6))
    ax.text(3.6,y+h-2.2,t,fontsize=12.8,fontweight='bold',color=ec,va='top')
    ax.text(3.6,y+h-6.4,s,fontsize=10.2,color='#2f3b47',va='top',linespacing=1.5)
steps=[
 ("① 지진계수 Cp 정하기 — 제3조의2제2항제3호가목 · 별표 1","Ss(= 2.5 × S, S = 지진구역계수 Z × 위험도계수 2.0, 제3조제18호·제19호 / KDS 41 17 00) → 별표 1에서 Cp, 사이값은 직선보간\n예시(가정): Ss 0.55 → Cp 0.41",13),
 ("② 가동중량 Wp 정하기 — 제3조제10호가목 · 제6조제2항제1호","용수가 충전된 배관 무게 × 1.15. 영향구역 안의 배관을 합산(횡방향: 수평주행·교차·가지배관 / 종방향: 가지배관 제외)\n상쇄배관 길이 합산(제10조제1항제5호·제2항제5호), 소방배관과 연결된 타 설비배관 포함(제6조제4항)",13),
 ("③ Fpw = Cp × Wp — 횡방향 · 종방향 각각(제6조제2항제3호)","또는 나목: KDS 비구조요소 설계지진력(허용응력설계법 외의 방법) × 0.7 을 Fpw로 적용",10),
 ("④ 버팀대·부재 확인 — 제9조제1항 · 제10조제1항제8호 · 제12조 · 제3조의2제3항","횡방향: Fpw ≤ 별표 3 영향구역 최대허용하중(배관 종류·구경·버팀대 간격별)\n버팀대 고정장치: 작용 수평지진하중 ≤ 허용하중 / 앵커볼트: 제조사 설계하중 × 0.43, 팽창성·화학성 등 정착 시 수평지진하중 × 1.5",13),
 ("⑤ 유효수직반력 — 제3조의2제2항제4호","수평설계지진력 > 0.5 Wp 이고 버팀대 각도가 수직으로부터 45° 미만, 또는 > 1.0 Wp 이고 60° 미만이면 유효수직반력에도 견디게 설치",10),
]
y=99
for t,s,h in steps:
    y-=h; box(y,h,t,s); y-=1.6
h=19; y-=h
box(y,h,"예시로 대조해 보기 — 별표 3 표 1(KSD3507, Fy 200 MPa) 100 mm, 횡방향 간격 12 m: 최대허용하중 3,842 N",
 "Cp 0.41(가정)이라면 Fpw = 0.41 × Wp ≤ 3,842 N → 영향구역(12 m) 안 Wp ≤ 3,842 ÷ 0.41 ≈ 9,371 N\n같은 배관이라도 간격 6 m이면 표값 8,168 N, 8 m이면 6,130 N — 간격을 줄이면 허용하중이 커지고 영향구역 Wp도 작아짐\nWp(배관 단위중량·충수 중량)는 배관 규격표·설계도서 값으로 계산 — 이 그림에 넣지 않음",ec=GRN,fc='#f1f8f1')
ax.text(2,1.0,'비축척 도식 · 조문 요지 · 예시의 Ss는 가정값 · 원문: 소방시설의 내진설계 기준(소방청고시 제2026-1호), 국가법령정보센터 2027. 1. 1. 확인',fontsize=8.8,color='#5b6671')
plt.savefig('fig2.png',bbox_inches='tight',facecolor='white'); print('ok')
