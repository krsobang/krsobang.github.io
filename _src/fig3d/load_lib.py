"""PC에서 받은 결과 파일(LIB64:…:END)을 fire_lib.js 로 푼다. 사용법: python3 _src/fig3d/load_lib.py <tool-results 파일>"""
import sys, re, gzip, base64, os
m = re.search(r'LIB64:([A-Za-z0-9+/=]+):END', open(sys.argv[1], encoding='utf-8').read())
if not m: sys.exit('LIB64 구간을 찾지 못함')
t = gzip.decompress(base64.b64decode(m[1])).decode('utf-8')
assert 'return{init,model,info' in t, 'fire_lib.js 형식이 바뀜'
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fire_lib.js')
open(out, 'w', encoding='utf-8').write(t); print('ok', out, len(t))
