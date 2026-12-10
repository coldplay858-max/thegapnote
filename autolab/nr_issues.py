# 사용법: python3 autolab/nr_issues.py  (저장소 폴더에서 실행)
# issue/today.json 을 읽어서 카드뉴스 오토랩 index.html 의
# "const NR_ISSUES_DATE=" ... "// NR_ISSUES_END" 한 줄을 만들어 출력해요.
import json, sys, os
base = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(base, '..', 'issue', 'today.json'), encoding='utf-8'))
keep = ['region', 'category', 'title', 'summary', 'why', 'source', 'url', 'when', 'where', 'price']
items = [{k: it.get(k, '') for k in keep if it.get(k, '')} for it in d.get('items', [])]
line = 'const NR_ISSUES_DATE=' + json.dumps(d.get('date', '')) + '; const NR_ISSUES=' + json.dumps(items, ensure_ascii=False).replace('<', '\\u003c') + '; // NR_ISSUES_END'
sys.stdout.write(line + '\n')
