import sys,json
def terms(w,p,L,P,D,K):
    a=[i for i in range(L) if w>>i&1]
    def idx(k,q,d):return ((k-2)*P+q%P)*D+min(d,D)-1
    if w&1:
        for k in range(2,K+1):
            if len(a)>k:yield idx(k,k*p+sum(a[:k]),a[k]),-1/k
            else:yield idx(k,0,D),-1/k
    else:
        d=next((i for i in range(1,L) if not w>>i&1),D)
        for k in range(2,K+1):yield idx(k,p,d),1
def solve(P,D,K):
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    L=D;N=1<<L;T=P*D*(K-1)
    I=[];J=[];V=[];B=[]
    def add(j,x):
        I.append(len(B));J.append(j);V.append(x)
    for p in range(P):
        for w in range(N):
            add(T,-1)
            add(T+1+p*(N//2)+w%(N//2),1);add(T+1+((p+1)%P)*(N//2)+w//2,-1)
            for i,v in terms(w,p,L,P,D,K):add(i,v)
            B.append(-(w&1))
    for k in range(2,K+1):
        def idx(q,d):return ((k-2)*P+q%P)*D+min(d,D)-1
        for p in range(P):
            add(idx(p,D),1);add(idx((p+1),D),-1);B.append(0)
            for i in range(1,D):
                for j in range(1,D):
                    add(idx(p,i+j),1);add(idx(p,i),-1);add(idx(p+i,j),-1);B.append(0)
    A=coo_matrix((V,(I,J))).tocsr()
    r=linprog([0]*T+[1]+[0]*(A.shape[1]-1-T),A,B,bounds=[(0,5)]*T+[(-10,10)]*(A.shape[1]-T),method='highs-ipm')
    print(P,D,K,r.message,r.fun,flush=True)
    if r.success:json.dump([round(x*10**9) for x in r.x[:T]],open('work/m%d-%d-%d.json'%(P,D,K),'w'))
if __name__=='__main__':solve(*map(int,sys.argv[1:]))
