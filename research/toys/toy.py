import numpy as np
rng=np.random.default_rng(0)
p=np.array([.5,.3,.15,.05]); I=np.eye(4)   # answers 54,63,48,56 to 7x8
def stats(r,b):
    g=(r-b)[:,None]*(I-p)          # score fn wrt logits
    m=p@g; v=(p[:,None]*(g-m)**2).sum()
    return m,v
for name,r in [('0/1',np.array([0,0,0,1.])),('10/11',np.array([10,10,10,11.]))]:
    for b in [0,p@r]:
        m,v=stats(r,b); print(name,'b=%.2f'%b,'E[g]',m.round(4),'total var %.4f'%v,'SNR |m|^2/var %.4f'%((m@m)/v))
# learning: single-sample REINFORCE, lr .5, w/ and w/o baseline
def run(r,base,steps=300,lr=.3,seeds=400,G=1):
    out=[]
    for s in range(seeds):
        z=np.log(p).copy(); R=np.random.default_rng(s); b=0;n=0
        for t in range(steps):
            q=np.exp(z-z.max());q/=q.sum()
            a=R.choice(4,p=q); rr=r[a]
            z+=lr*(rr-(b if base else 0))*(I[a]-q)
            n+=1; b+=(rr-b)*0.1 if n>1 else rr
        q=np.exp(z-z.max());q/=q.sum(); out.append(q[3])
    return np.mean(np.array(out)>.9)
for r in ([0,0,0,1.],[10,10,10,11.]):
    print(r,'frac seeds ending with P(correct)>.9: nobase',run(np.array(r),0),'base',run(np.array(r),1))
for k,G in [(1,8),(4,8),(7,8)]:
    x=np.array([1]*k+[0]*(G-k)); print('GRPO',k,G,'adv correct %.3f wrong %.3f'%((1-x.mean())/x.std(),(-x.mean())/x.std()) , 'DrGRPO %.3f %.3f'%(1-x.mean(),-x.mean()))
print('all-fail group p=.05 G=8 %.3f G=64 %.4f'%(.95**8,.95**64))
print('1.01^1000 %.0f 0.99^1000 %.2e'%(1.01**1000,.99**1000))
for n in (4,16,64,1000): print('BoN KL (exact, continuous reward) n=%d %.3f nats'%(n,np.log(n)-(n-1)/n))
for beta in (1,.5,.2,.1):
    w=p*np.exp(np.array([0,0,0,1.])/beta); w/=w.sum(); print('beta',beta,'pi*',w.round(3),'KL %.3f'%(w@np.log(w/p)))
for k in (1,10,100,1000): print('pass@k k=%d base %.3f  RL %.3f'%(k,1-(1-.02)**k,.6*(1-.1**k)))
# majority vote: p correct .4, wrong spread over 6 answers .1
for n in (1,5,15,40):
    c=rng.multinomial(n,[.4]+[.1]*6,size=200000); mx=c.max(1); tie=(c==mx[:,None]).sum(1); print('vote n=%d acc %.3f'%(n,((c[:,0]==mx)/tie).mean()))
