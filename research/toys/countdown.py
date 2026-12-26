import numpy as np, itertools
def moves(s):
    out=[]
    for i,j in itertools.combinations(range(len(s)),2):
        a,b=max(s[i],s[j]),min(s[i],s[j]); rest=[s[k] for k in range(len(s)) if k not in(i,j)]
        for op,v in (('+',a+b),('-',a-b),('x',a*b)): out.append((f'{a}{op}{b}={v}',tuple(sorted(rest+[v]))))
    return out
def val(s,t):
    if len(s)==1: return float(s[0]==t)
    m=moves(s); return np.mean([val(x,t) for _,x in m])
for s,t in [((3,5,7),22),((2,3,4),24),((3,5,7),26),((2,5,6),16),((1,4,6),24)]:
    print(s,t,'V0=%.4f'%val(s,t),[(m,round(val(x,t),3)) for m,x in moves(s)])
# tabular 2-step policy, GRPO variants on (3,5,7)->22
s0=(3,5,7);t=22
S={s0:moves(s0)}
for _,x in moves(s0): S[x]=moves(x)
def soft(z): z=z-z.max(); e=np.exp(z); return e/e.sum()
def roll(P,R):
    s=s0;tr=[]
    while len(s)>1:
        p=P[s];a=R.choice(len(p),p=p);tr.append((s,a));s=S[s][a][1]
    return tr,float(s[0]==t)
def exact(P,s=s0): return float(s[0]==t) if len(s)==1 else sum(p*exact(P,x) for p,(_,x) in zip(P[s],S[s]))
def train(mode,G=8,steps=300,lr=.5,seed=0,shift=0):
    R=np.random.default_rng(seed);Z={s:np.zeros(len(m)) for s,m in S.items()};c=[]
    for k in range(steps):
        P={s:soft(z) for s,z in Z.items()};c.append(exact(P))
        rs=[roll(P,R) for _ in range(G)];r=np.array([x[1] for x in rs])+shift
        if mode=='none':A=r
        elif mode=='mean':A=r-r.mean()
        elif mode=='grpo':A=(r-r.mean())/(r.std()+1e-6)
        g={s:np.zeros_like(z) for s,z in Z.items()}
        for (tr,_),a in zip(rs,A):
            for s,ac in tr: e=-P[s].copy();e[ac]+=1;g[s]+=a*e/G
        for s in Z: Z[s]+=lr*g[s]
    return c
print('exact start',exact({s:np.ones(len(m))/len(m) for s,m in S.items()}))
for mode,shift in [('none',0),('none',10),('mean',10),('grpo',10)]:
    C=np.array([train(mode,seed=i,shift=shift) for i in range(60)])
    print(mode,'shift',shift,'mean success @0,50,100,200,299',C[:,[0,50,100,200,299]].mean(0).round(3),'frac>.9',(C[:,-1]>.9).mean())
for G in (2,8,32):
    C=np.array([train('grpo',G=G,seed=i,steps=100) for i in range(40)]);print('grpo G',G,C[:,[0,20,50,99]].mean(0).round(3))
