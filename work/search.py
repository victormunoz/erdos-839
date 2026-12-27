import sys,json
def shifts(w,L,k):
    pos=[i for i in range(L) if w>>i&1]
    mask=1
    for j in range(1,len(pos)-k+1):
        d=sum(pos[j:j+k])-sum(pos[:k])
        if d>=L:break
        mask|=1<<d
    for i in range(L):
        yield (mask<<i)&((1<<L)-1), ((mask-1)<<i)&((1<<L)-1)
def solve(L,K):
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    N=1<<L
    I=[];J=[];V=[];B=[]
    def add(j,x):
        I.append(len(B));J.append(j);V.append(x)
    for w in range(N):
        add(0,-1)
        add(1+w%(N//2),1);add(1+w//2,-1)
        for k in range(2,K+1):
            t=1+N//2+(k-2)*N
            add(t+N-1-w,1)
            if w&1:
                for a,b in shifts(w,L,k):
                    add(t+a,-1/k);add(t+b,1/k)
        B.append(-(w&1))
    for k in range(2,K+1):
        t=1+N//2+(k-2)*N
        for w in range(N):
            for i in range(L):
                if not w>>i&1:
                    add(t+w,1);add(t+w+(1<<i),-1);B.append(0)
    A=coo_matrix((V,(I,J))).tocsr()
    r=linprog([1]+[0]*(A.shape[1]-1),A,B,bounds=[(-5,5)]*(1+N//2)+[(0,5)]*(N*(K-1)),method='highs-ipm')
    print(L,K,r.message,r.fun,flush=True)
    if r.success:
        z=[round(x*10**9) for x in r.x]
        for k in range(2,K+1):
            t=1+N//2+(k-2)*N
            z[t:t+N]=[v-z[t] for v in z[t:t+N]]
        json.dump(z,open('work/z%d-%d.json'%(L,K),'w'))
if __name__=='__main__':solve(*map(int,sys.argv[1:]))
