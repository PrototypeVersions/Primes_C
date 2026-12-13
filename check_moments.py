#!/usr/bin/env python3
from fractions import Fraction as F
from math import comb, isqrt
import sys

def q(k):
    return -(k-1)*(k-2)*(k-3)//6

assert [q(k) for k in range(7)] == [1,0,0,0,-1,-4,-10]
for N in range(2,9):
    assert q(N-2) == 10-6*N+3*comb(N,2)-comb(N,3)
cert = 1-F(27,32)**2-2*F(13,10)/256-8*F(27,32)/256-F(10,256**2)
assert cert > F(1,4)
print('Rational lower certificate:', cert, float(cert))

def trial(X):
    prime = bytearray([1])*(X+1)
    prime[:2] = bytes(2)
    for p in range(2,isqrt(X)+1):
        if prime[p]:
            prime[p*p::p] = bytes((X-p*p)//p+1)
    rough = bytearray([1])*(X+1)
    sf = bytearray([1])*(X+1)
    omega = bytearray(X+1)
    for p in range(2,X+1):
        if not prime[p]: continue
        if p**9 <= X**2:
            rough[p::p] = bytes(X//p)
        if p*p <= X:
            sf[p*p::p*p] = bytes(X//(p*p))
        power=p
        while power<=X:
            for n in range(power,X+1,power): omega[n]+=1
            power*=p
    c=[0]*7; cs=[0]*7; D=[0]*4; Dp=[0]*4
    for m in range(max(4,X//3+1),2*X//3+1):
        if not (rough[m] and rough[m-2]): continue
        N=omega[m]+omega[m-2]; k=N-2
        assert 0<=k<=6
        c[k]+=1
        if sf[m] and sf[m-2]:
            cs[k]+=1
            for j in range(4):
                D[j]+=comb(N,j)
                Dp[j]+=(1-(-1)**N)*comb(N,j)
    coeff=[10,-6,3,-1]
    score=sum(a*b for a,b in zip(coeff,D))
    assert score==sum(q(k)*v for k,v in enumerate(cs))<=c[0]
    parity=sum(a*b for a,b in zip(coeff,Dp))
    assert parity==-8*cs[5]<=0
    print(f'X={X:,}: counts={c}; squarefree={cs}; moments={D}; cubic={score}; parity-deleted cubic={parity}')

for X in map(int,sys.argv[1:] or ['100000','300000','1000000','3000000']): trial(X)
