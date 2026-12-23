"""Quiz fairness without ties: only questions where the choices visibly differ in length."""
import json,sys
C=json.loads(open(sys.argv[1]).read()) if len(sys.argv)>1 else json.load(open('src/py.content.json'))
t={'longest':0,'joint longest':0,'middle':0,'joint shortest':0,'shortest':0}; mid=[]
for m in C['modules']:
    for j,q in enumerate(m['quiz']):
        n=[len(o) for o in q['options']]; a=n[q['answer']]; hi,lo=max(n),min(n)
        if hi<=1.25*lo or hi-lo<4: continue
        k='longest' if a==hi else 'shortest' if a==lo else 'middle'
        if k!='middle' and n.count(a)>1: k='joint '+k
        if k=='middle': mid.append(f"{m['id']}.{j+1}")
        t[k]+=1
print(sum(t.values()),t,'middle %d%%'%(100*t['middle']/sum(t.values())),mid)
