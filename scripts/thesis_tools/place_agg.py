"""場域層機讀彙總：解析 語料/細讀檔案/場域層/L*.md 檔末「## 機讀」JSON，寫 _彙總/場域層_機讀彙總.json 與 場域層_場所表.tsv。
用法：python3 scripts/thesis_tools/place_agg.py  （自 repo 根目錄）"""
import json,re,glob,os,csv
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')+'/'
base=W+'語料/細讀檔案/場域層/'
tab={l.split('\t')[0]:l.split('\t') for l in open(W+'語料/細讀檔案/細讀用本/場域層輪/_對照表.tsv',encoding='utf-8').read().strip().split('\n')[1:]}
out={}; bad=[]
for f in sorted(glob.glob(base+'L*.md')):
    s=open(f,encoding='utf-8').read()
    m=re.search(r'## 機讀.*?```(?:json)?\s*(\{.*?\})\s*```',s,re.S)
    if not m: bad.append(f); continue
    try: j=json.loads(m.group(1))
    except Exception as e: bad.append(f+' '+str(e)); continue
    out[j.get('l',os.path.basename(f)[:3])]=j
os.makedirs(W+'語料/細讀檔案/_彙總',exist_ok=True)
json.dump(out,open(W+'語料/細讀檔案/_彙總/場域層_機讀彙總.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
with open(W+'語料/細讀檔案/_彙總/場域層_場所表.tsv','w',encoding='utf-8',newline='') as fh:
    wr=csv.writer(fh,delimiter='\t')
    wr.writerow(['臨時編號','語料編號','舊碼','篇名','場所編號','歸一名','性質','所在','段序','環節','相合','情感','可進入性','劃定','描寫','反覆','附著','離返','地方感','已拆改','名單','出場方式','過去時間'])
    for l,j in sorted(out.items()):
        r=tab.get(l,[l,'','',''])
        for p in j.get('places',[]):
            wr.writerow([l,r[1],r[2],r[3],p.get('id'),p.get('name'),p.get('kind'),p.get('where'),','.join(map(str,p.get('segs',[]))),'+'.join(p.get('modes',[])),p.get('fit'),'+'.join(p.get('affect',[]) if isinstance(p.get('affect'),list) else [str(p.get('affect'))]),p.get('access'),p.get('demarcation'),p.get('description'),p.get('repeat'),p.get('attach'),p.get('return'),p.get('place_sense'),p.get('altered'),p.get('list'),p.get('list_mode'),p.get('past_time')])
print('parsed',len(out),'bad',bad)
