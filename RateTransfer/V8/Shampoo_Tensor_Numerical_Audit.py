import numpy as np
rng=np.random.default_rng(291026)

def matpow(A,p):
    z,U=np.linalg.eigh(A);return (U*(z**p))@U.T

def mvec(T): return np.asarray(T).reshape(-1)

def hs(S,pow):
    H=np.array([[1.0]])
    for si in S:H=np.kron(H,matpow(si,pow))
    return H

min_sec=100;min_mono=100;min_reset=100;max_gap=0
for d in [2,3,4]:
    for it in range(500):
        dims=tuple(int(rng.integers(1,4)) for i in range(d))
        G=rng.normal(size=dims)
        S=[];Snew=[]
        for i,di in enumerate(dims):
            A=rng.normal(size=(di,di));s=A.T@A+ (0.1+rng.uniform())*np.eye(di)
            U=np.moveaxis(G,i,0).reshape(di,-1)
            S.append(s);Snew.append(s+U@U.T)
        H=hs(S,1/(2*d));Hn=hs(Snew,1/(2*d));v=mvec(G)
        alpha=float(rng.uniform(.05,1.5));x=rng.normal(size=v.size);sstar=rng.normal(size=v.size)
        p=x-sstar
        Hinv=np.linalg.inv(H);Hninv=np.linalg.inv(Hn)
        var=float(v@Hninv@v)
        sec=(2/d)*sum(np.trace(matpow(b,.5)-matpow(a,.5)) for a,b in zip(S,Snew))
        min_sec=min(min_sec,sec-var)
        min_mono=min(min_mono,np.linalg.eigvalsh(Hn-H).min())
        F=lambda p,H:float(p@H@p/(2*alpha))
        J=F(p-alpha*Hninv@v,Hn)-F(p-alpha*Hinv@v,H)
        formula=(p@(Hn-H)@p)/(2*alpha)+alpha*(v@(Hninv-Hinv)@v)/2
        max_gap=max(max_gap,abs(J-formula))
        min_reset=min(min_reset,((p@(Hn-H)@p)/(2*alpha))-J)
print({'min_trace_budget_slack':min_sec,'min_tensormetric_eigen_increment':min_mono,'max_switch_formula_residual':max_gap,'min_switch_negative_credit':min_reset})
assert min_sec > -1e-7 and min_mono >-1e-7 and max_gap<1e-8 and min_reset>-1e-8
# Direct literal per-step certificate with metric budget, for a deterministic sampled gradient;
# comparator xstar and bounded radius D=||p||, check pathwise.
max_fail=-1e10
for q in [1,2,3]:
    for it in range(500):
        dims=tuple(int(rng.integers(1,4)) for _ in range(q))
        G=rng.normal(size=dims);v=G.reshape(-1);p=rng.normal(size=v.size);D=np.linalg.norm(p)
        S=[];Sn=[]
        for i,di in enumerate(dims):
            A=rng.normal(size=(di,di));Z=A@A.T+.4*np.eye(di)
            U=np.moveaxis(G,i,0).reshape(di,-1);S.append(Z);Sn.append(Z+U@U.T)
        H=hs(S,1/(2*q));Hn=hs(Sn,1/(2*q));alpha=.7
        Fe= .5/alpha*p@H@p
        fn= .5/alpha*(p-alpha*np.linalg.solve(Hn,v))@Hn@(p-alpha*np.linalg.solve(Hn,v))
        db = D**2/(2*alpha)*(np.trace(Hn)-np.trace(H))+(alpha/q)*sum(np.trace(matpow(b,.5)-matpow(a,.5)) for a,b in zip(S,Sn))
        residual=fn+p@v-Fe-db
        max_fail=max(max_fail,residual)
print('max pathwise one-step transfer residual:',max_fail)
assert max_fail<1e-8
# Independent finite-difference audit of the signed moving-SDE generator
# for q=2, with a two-point oracle and genuinely noncommuting accumulators.
max_generator_error=0.0; min_tensor_res=1e6
for it in range(90):
    dims=(2,2);q=2;a=[.25,.25];eta=.31
    p=rng.normal(size=4); D=1.3*np.linalg.norm(p)+.01
    b=rng.normal(size=4)*.35
    noise=rng.normal(size=4)*.4
    sigma=np.outer(noise,noise); M=sigma+np.outer(b,b)
    G0=(b+noise).reshape(dims);G1=(b-noise).reshape(dims)
    Q=[];S=[]
    for i,di in enumerate(dims):
        A=rng.normal(size=(di,di));S.append(.5*np.eye(di)+A@A.T)
        Z0=np.moveaxis(G0,i,0).reshape(di,-1);Z1=np.moveaxis(G1,i,0).reshape(di,-1)
        Q.append((Z0@Z0.T+Z1@Z1.T)/2)
    H=hs(S,.25);Hi=np.linalg.inv(H)
    def energy(z,Ss):
        Hs=hs(Ss,.25)
        return z@Hs@z/(2*eta)-D**2*np.trace(Hs)/(2*eta)-eta*.5*sum(np.trace(matpow(x,.5)) for x in Ss)
    h=1e-5
    DS=(energy(p,[S[i]+h*Q[i] for i in range(2)])-energy(p,[S[i]-h*Q[i] for i in range(2)]))/(2*h)
    position=-p@b+eta*.5*np.trace(Hi@sigma)
    numerical=position+DS
    DH=(hs([S[i]+h*Q[i] for i in range(2)],.25)-hs([S[i]-h*Q[i] for i in range(2)],.25))/(2*h)
    Rmetric=(D**2*np.trace(DH)-p@DH@p)/(2*eta)
    tensor_grad=sum(.25*np.trace(matpow(S[i],-.5)@Q[i]) for i in range(2))
    Rtensor=eta*.5*(2*tensor_grad-np.trace(Hi@M))
    Rmean=eta*.5*(b@Hi@b)
    analytic=-p@b-Rmetric-Rtensor-Rmean
    max_generator_error=max(max_generator_error,abs(numerical-analytic))
    min_tensor_res=min(min_tensor_res,Rtensor)
print({'max_generator_residual':max_generator_error,'minimum_tensor_reserve':min_tensor_res})
assert max_generator_error<3e-7 and min_tensor_res>-1e-8
# Unequal mode exponents a_j >=0, sum=1/2, including one-sided limits.
minimum_weighted_slack=1e8
for q in [1,2,3,4]:
    for it in range(300):
        dims=tuple(int(rng.integers(1,4)) for _ in range(q))
        G=rng.normal(size=dims);v=G.flatten()
        aa=rng.dirichlet(np.ones(q))*.5 if q>1 else np.array([.5])
        if q>1 and it%17==0:
            aa[0]=.5;aa[1:]=0
        S=[];Sp=[]
        for i,di in enumerate(dims):
            A=rng.normal(size=(di,di));base=A@A.T+.3*np.eye(di)
            Gi=np.moveaxis(G,i,0).reshape(di,-1)
            S.append(base);Sp.append(base+Gi@Gi.T)
        Hp=np.array([[1.]])
        for si,ai in zip(Sp,aa):Hp=np.kron(Hp,matpow(si,-ai))
        var=float(v@Hp@v)
        psi_diff=2*sum(float(ai*np.trace(matpow(b,.5)-matpow(a,.5))) for ai,a,b in zip(aa,S,Sp))
        minimum_weighted_slack=min(minimum_weighted_slack,2*psi_diff-var)
print('min weighted operator/secant slack:',minimum_weighted_slack)
assert minimum_weighted_slack>-1e-8

# Exact frozen SDE semigroup moment matching on two-point (non-Gaussian) gradients.
max_weak_defect=0.
for it in range(300):
    A=rng.normal(size=(4,4));H=A@A.T+.1*np.eye(4);Hi=np.linalg.inv(H)
    xx=rng.normal(size=4);xstar=rng.normal(size=4)
    b=rng.normal(size=4);eps=rng.normal(size=4)*.8
    eta=.3
    E=lambda u:float((u-xstar)@H@(u-xstar)/(2*eta))
    discrete=.5*(E(xx-eta*Hi@(b+eps))+E(xx-eta*Hi@(b-eps)))
    semigroup=E(xx)-(xx-xstar)@b+eta*.5*(b@Hi@b+eps@Hi@eps)
    max_weak_defect=max(max_weak_defect,abs(discrete-semigroup))
print('max frozen SDE semigroup moment residual:',max_weak_defect)
assert max_weak_defect<1e-10