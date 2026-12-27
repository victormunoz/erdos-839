from search import shifts
import sys,json
def solve(L,P,K,M):
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    N=1<<L
    I=[];J=[];V=[];B=[];ids={}
    def add(x,v):
        I.append(len(B));J.append(ids.setdefault(x,len(ids)));V.append(v)
    for m in range(1,M+1):
      for p in range(P):
        for w in range(N):
            add(('c',m),-1)
            add(('a',m,p,w%(N//2)),1);add(('a',m,(p+1)%P,w//2),-1)
            a=[i for i in range(L) if w>>i&1]
            for k in range(2,K+1):
                if m*k<=M:add(('h',m,k,p,w),1)
                if m<k:continue
                u=m//k
                if w&1:
                    if len(a)<k and P>1:
                        add(('min',u,k),-1)
                    else:
                        q=k*p+sum(a[:k])
                        for i,(x,y) in enumerate(shifts(w,L,k)):
                            add(('s',u,k,(q-i)%P,x),-1)
                            add(('s',u,k,(q-i)%P,y),1)
            B.append(-(w&1))
    for k in range(2,K+1):
      for u in range(1,M//k+1):
        for p in range(P):
            if P>1:
                add(('min',u,k),1)
                for i in range(L):
                    add(('s',u,k,(p-i)%P,1<<i),-1);add(('s',u,k,(p-i)%P,0),1)
                B.append(0)
            for s in range(N):
                if any(s&(s>>i) for i in range(1,k)):continue
                w=N-1-s
                while True:
                    add(('h',u,k,p,w),-1)
                    add(('s',u,k,p,s),1);add(('s',u,k,p,0),-1)
                    add(('v',u,k,p,w%(N//2),s%(N//2)),1)
                    add(('v',u,k,(p+1)%P,w//2,s//2),-1)
                    B.append(0)
                    if not w:break
                    w=(w-1)&(N-1-s)
    A=coo_matrix((V,(I,J))).tocsr()
    print(A.shape,flush=True)
    r=linprog([1/(x[1]*(x[1]+1)) if x[0]=="c" else 0 for x in ids],A,B,bounds=(-5,5),method='highs-ipm')
    print(L,P,K,M,r.message,r.fun+1/(M+1),flush=True)
    if r.success:json.dump([[x,round(r.x[i]*10**9)] for x,i in ids.items()],open('work/b%d-%d-%d-%d.json'%(L,P,K,M),'w'))
if __name__=='__main__':solve(*map(int,sys.argv[1:]))
