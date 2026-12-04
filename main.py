import json,os,re
W={'happy':('yay','wonderful','lovely news'),'sad':('sorry','hug','I am here'),'tired':('rest','nap','up, you earned it'),'anxious':('breathe','steady','with me'),'angry':('unfair','vent','I hear you'),'excited':('woohoo','buzzing','so amazing'),'lonely':('beside','together','you, always'),'bored':('game','puzzle','on, your move')}
F=re.compile(r'[^\W_]+').findall
def N(s):return[w for w in F(s)if w[0].isupper()and w!='I']
def S(c):
 n,m,h,g=c['name'],c['mood'],c['history'],c['message']
 u=[x[6:]for x in h if x[:6]=='user: ']
 p=[x[11:]for x in h if x[:11]=='companion: ']
 d=set(w.lower()for w in F(g)if len(w)>2)
 b=[l for l in u if any(len(w)>2 and w.lower() in d for w in F(l))]
 e=[]
 for l in b:
  for x in N(l):
   if x not in e:e.append(x)
 def R(i):
  r='Oh %s, %s, %s.'%(n,W[m][i],W[m][2])
  if e:r+=' I remember '+' and '.join(e)+'.'
  return r
 r=R(0)
 if p and[w.lower()for w in F(r)]==[w.lower()for w in F(p[-1])]:r=R(1)
 t=[]
 for x in N(g):
  if x not in t:t.append(x)
 return{'reply':r,'remember':t}
E=os.environ.get
I=E('MAKEFUN_INPUT_DIR','/input')
O=E('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f.endswith('.in'):
  a=S(json.load(open(I+'/'+f,encoding='utf-8')))
  open(O+'/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps(a)+'\n')
