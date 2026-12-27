import sys,json
def build(P,D,K,H,save=None):
    N=1<<H
    I=[];J=[];V=[];B=[];ids={}
    def add(x,v):
        I.append(len(B));J.append(ids.setdefault(x,len(ids)));V.append(v)
    def state(p,w):
        a=[]
        for i in range(D-1):
            if w>>i&1:a.append(i)
            if len(a)==K:break
        return ('a',p%P,w%(N//2),*a)
    for p in range(P):
        for w in range(1<<D):
            a=[i for i in range(D) if w>>i&1]
            if len(a)>K+1 and a[-1]>=H:continue
            add('c',-1)
            add(state(p,w),1);add(state(p+1,w//2),-1)
            for k in range(2,K+1):
                add(('h',k,p,w%N),1)
                if w&1:
                    if len(a)<k:add(('min',k),-1/k)
                    else:add(('s',k,(k*p+sum(a[:k]))%P,a[k] if len(a)>k else D),-1/k)
            B.append(-(w&1))
    for k in range(2,K+1):
        for p in range(P):
            add(('min',k),1);add(('s',k,p,D),-1);B.append(0)
            for w in range(N):
                for d in range(1,D+1):
                    if d<H and w>>d&1:continue
                    for b in range(1+int(not w&1 and d>=k)):
                        add(('h',k,p,w),-1)
                        if b:add(('s',k,p,d),1)
                        add(('v',k,p,w%(N//2),1 if b else min(d+1,D)),1)
                        add(('v',k,(p+1)%P,w//2,d),-1)
                        B.append(0)
    return ids,I,J,V,B
def solve(P,D,K,H):
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    ids,I,J,V,B=build(P,D,K,H)
    A=coo_matrix((V,(I,J))).tocsr()
    print(A.shape,flush=True)
    r=linprog([1]+[0]*(A.shape[1]-1),A,B,bounds=(-5,5),method='highs-ds')
    print(P,D,K,H,r.message,r.fun,flush=True)
    if r.success:json.dump([[x,round(r.x[i]*10**9)] for x,i in ids.items()],open('work/g%d-%d-%d-%d.json'%(P,D,K,H),'w'))
if __name__=='__main__':solve(*map(int,sys.argv[1:]))
