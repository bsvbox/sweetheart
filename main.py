import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
VARIANTS = [
    "tell me more, i am listening",
    "i am here for you, go on",
    "take your time, tell me all of it",
    "i hear you, go on",
]
d=os.environ['MAKEFUN_INPUT_DIR']
f=os.listdir(d)[0]
c=json.load(open(d+'/'+f))
n,m,h,s=c['name'],c['mood'],c['history'],c['message']
W=lambda t:re.findall(r'\w+',t)
g={w.lower() for w in W(s)if len(w)>2}
R=[x for t in h if t[:6]=='user: ' for w in[W(t[6:])]if any(len(y)>2 and y.lower() in g for y in w)for x in w if x!='I' and x[0].isupper()]
r=f"{n}, {M[m]} {VARIANTS[sum(s.encode())%4]}."
if R:r+=" i remember "+" and ".join(R)+"."
open(os.environ['MAKEFUN_OUTPUT_DIR']+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[x for x in W(s)if x!='I' and x[0].isupper()]})+'\n')
