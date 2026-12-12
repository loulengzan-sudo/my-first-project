import json,re,glob,os
import os
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')+'/'
base=W+'語料/細讀檔案/文化層/'
out={}
for f in sorted(glob.glob(base+'M*.md')):
    s=open(f,encoding='utf-8').read()
    m=re.search(r'## 機讀.*?```(?:json)?\s*(\{.*?\})\s*```',s,re.S)
    j=json.loads(m.group(1)); out[j.get('m',os.path.basename(f)[:3])]=j
json.dump(out,open(W+'語料/細讀檔案/_彙總/文化層_機讀彙總.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('parsed',len(out))
