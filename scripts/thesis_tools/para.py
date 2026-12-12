import sys,re
import os
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')+'/'
tab={l.split('\t')[2]:l.split('\t')[0] for l in open(W+'語料/細讀檔案/細讀用本/文化層輪/_對照表.tsv',encoding='utf-8').read().strip().split('\n')[1:]}
def get(w,segs,maxlen=400):
    m=tab[w]; lines=open(W+f'語料/細讀檔案/細讀用本/文化層輪/{m}.txt',encoding='utf-8').read().split('\n')
    page=None; out={}
    for l in lines:
        mm=re.match(r'^(\d+)\t(.*)$',l)
        if not mm: continue
        n=int(mm.group(1)); t=mm.group(2)
        for p in re.findall(r'〔頁([0-9]+(?:·推定)?)〕',t): page=p
        if n in segs: out[n]=(page,t)
    for n in segs:
        p,t=out.get(n,(None,'<無>'))
        print(f'{w} ¶{n} 〔頁{p}〕 {t[:maxlen]}')
if __name__=='__main__':
    get(sys.argv[1],[int(x) for x in sys.argv[2].split(',')],int(sys.argv[3]) if len(sys.argv)>3 else 400)
