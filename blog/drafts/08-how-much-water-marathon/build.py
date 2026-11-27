import re, csv, io, glob
def parts(f):
    s=open(f).read()
    d={}
    for k,v in re.findall(r'<!-- (\w+) -->\n(.*?)(?=\n<!-- \w+ -->|\Z)',s,re.S): d[k]=v.strip()
    return d
en,es=parts('en.md'),parts('es.md')
meta={
 'slug':'how-much-water-marathon',
 'meta_title_en':'How much water to drink in a marathon: the research',
 'meta_title_es':'Cuánta agua tomar en un maratón: qué dice la ciencia',
 'meta_description_en':'No study sets one amount. What research says on drinking to thirst, the 2% rule, what elite marathoners drink and the risk of drinking too much.',
 'meta_description_es':'Ningún estudio fija una cantidad. Qué dice la ciencia sobre tomar según la sed, la regla del 2%, lo que toman los élite y el riesgo de tomar de más.',
 'study_slugs':'',
 'published_date':'2026-12-01',
 'cover_stat_en':'13%','cover_stat_es':'13%',
 'cover_label_en':'of Boston Marathon runners tested finished with low blood sodium',
 'cover_label_es':'de corredores evaluados en Boston terminó con el sodio bajo',
 'cover_pillar':'Hydration',
}
for k in ['cover_label_en','cover_label_es']: assert len(meta[k].split())<12,(k,len(meta[k].split()))
for k in ['meta_title_en','meta_title_es','title_en','title_es']:
    v=meta.get(k) or (en if k.endswith('en') else es)['title']; assert len(v)<60,(k,len(v))
for k in []: assert len(meta[k])<60,(k,len(meta[k]))
for k in ['meta_description_en','meta_description_es']: assert len(meta[k])<155,(k,len(meta[k]))
def embed(text, lang):
    first=[True]
    def rep(m):
        snip=open(f"figures/{m.group(1)}-{lang}.html").read()
        if not first[0]: snip=snip.split('</style>',1)[1].strip()
        first[0]=False
        return snip.strip()
    return re.sub(r'<!-- fig:([\w-]+) -->', rep, text)
def body(d, lang='en'): return embed(d['body'], lang)+'\n\n'+d['cta']
import json
def faq_json(t):
    items=[]
    for blk in re.split(r'\n(?=### )', t.strip()):
        q,_,a=blk.partition('\n'); items.append({'q':q.lstrip('#').strip(),'a':a.strip()})
    return json.dumps(items, ensure_ascii=False)
def study_urls(*texts):
    seen=[]
    for t in texts:
        for u in re.findall(r'\((https://(?:doi\.org|pubmed\.ncbi\.nlm\.nih\.gov|pmc\.ncbi\.nlm\.nih\.gov|www\.sciencedirect\.com)/[^)\s]+)\)', t):
            if u not in seen: seen.append(u)
    return json.dumps(seen)
meta['study_slugs']=study_urls(en['body'],en['faq'])
row={'slug':meta['slug'],'title_en':en['title'],'title_es':es['title'],'answer_en':en['answer'],'answer_es':es['answer'],
 'body_en':body(en,'en'),'body_es':body(es,'es'),'faq_en':faq_json(en['faq']),'faq_es':faq_json(es['faq']),
 'meta_title_en':meta['meta_title_en'],'meta_title_es':meta['meta_title_es'],'meta_description_en':meta['meta_description_en'],
 'meta_description_es':meta['meta_description_es'],'study_slugs':meta['study_slugs'],'published_date':meta['published_date'],'cover_stat_en':meta['cover_stat_en'],'cover_stat_es':meta['cover_stat_es'],'cover_label_en':meta['cover_label_en'],'cover_label_es':meta['cover_label_es'],'cover_pillar':meta['cover_pillar']}
hdr='slug,title_en,title_es,answer_en,answer_es,body_en,body_es,faq_en,faq_es,meta_title_en,meta_title_es,meta_description_en,meta_description_es,study_slugs,published_date,cover_stat_en,cover_stat_es,cover_label_en,cover_label_es,cover_pillar'.split(',')
with open('how-much-water-marathon.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=hdr,quoting=csv.QUOTE_ALL); w.writeheader(); w.writerow(row)
def wc(t): t=re.sub(r'<!--.*?-->','',t); t=re.sub(r'\]\([^)]*\)',']',t); return len(re.findall(r"[A-Za-zÀ-ÿ0-9][\w'.%/-]*",t))
print({k:(len(meta[k])) for k in meta if k.startswith('meta')})
print('words en',wc('\n'.join(en.values())),'es',wc('\n'.join(es.values())))
allt=open('en.md').read()+open('es.md').read()
print('dashes',len(re.findall('[–—]',allt)))
# Validation
import json
rows=list(csv.reader(open('how-much-water-marathon.csv',newline='')))
assert rows[0]==hdr and len(rows)==2 and all(len(r)==20 for r in rows), 'field count'
d=dict(zip(rows[0],rows[1]))
for k in ['faq_en','faq_es','study_slugs']: json.loads(d[k])
for f in json.loads(d['faq_en'])+json.loads(d['faq_es']): assert f['q'] and f['a']
assert d['cover_pillar'] in ['Gut','Hydration','Heat','Terrain','Durability','Pacing','Taper']
for u in json.loads(d['study_slugs']):
    assert u in d['body_en'] and u in d['body_es'], ('not linked in body', u)
full=open('how-much-water-marathon.csv').read()
assert not re.search('[–—]',full), 'dash in csv'
assert '!' not in re.sub(r'<!--.*?-->|<!doctype','',d['body_en']+d['body_es']+d['answer_en']+d['answer_es']+d['faq_en']+d['faq_es']), 'exclamation'
print('valid; studies',len(json.loads(d['study_slugs'])))

# Every number identical in EN and ES
from collections import Counter
def nums(f):
    t=open(f).read(); t=re.sub(r'\([^)]*https?://[^)]*\)','',t); t=re.sub(r'https?://\S+','',t)
    return Counter(re.findall(r'\d+(?:[.,:]\d+)*',t))
assert nums('en.md')==nums('es.md'), (nums('en.md')-nums('es.md'), nums('es.md')-nums('en.md'))
for f in glob.glob('figures/fig*-en.html'):
    assert nums(f)==nums(f.replace('-en.html','-es.html')), f
print('numbers match EN/ES')
