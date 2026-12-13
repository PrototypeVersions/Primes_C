#!/usr/bin/env python3
"""Exact finite checks for direct divisor minorant, no analytic assumptions."""
from math import comb,isqrt
from fractions import Fraction as F
import sys
def score3(a,b):
    return 3*(1-a)*(1-b)-2*(comb(a,2)+comb(b,2))
assert [[score3(a,b) for b in (0,1,3)] for a in (0,1,3)]==[[3,0,-12],[0,0,-6],[-12,-6,0]]
assert 1-12*F(5,216)==F(13,18)
def trial(X):
    prime=bytearray([1])*(X+1);prime[:2]=bytes(2)
    om=bytearray(X+1);sf=bytearray([1])*(X+1)
    rough=[bytearray([1])*(X+1) for _ in range(3)]
    marks=bytearray(X+1)
    for p in range(2,isqrt(X)+1):
        if prime[p]:prime[p*p::p]=bytes((X-p*p)//p+1)
    for p in range(2,X+1):
        if not prime[p]:continue
        for rr,cond in zip(rough,[p**9<=X**2,p**4<=X,p**10<=X**3]):
            if cond:rr[p::p]=bytes(X//p)
        if p*p<=X:
            sf[p*p::p*p]=bytes(X//(p*p))
            if p**10>X**3:
                for n in range(p*(p+1),X+1,p):marks[n]+=1
        q=p
        while q<=X:
            for n in range(q,X+1,q):om[n]+=1
            q*=p
    scores=[]
    for mode,rr in enumerate(rough):
        twins=score=0
        for n in range(max(4,X//3+1),2*X//3+1):
            if not (rr[n] and rr[n-2] and sf[n] and sf[n-2]):continue
            i,j=om[n]-1,om[n-2]-1;twins+=i==j==0
            if mode==0:score+=-(i+j-1)*(i+j-2)*(i+j-3)//6
            elif mode==1:score+=2-2*i-2*j+2*i*j-comb(i,2)-comb(j,2)
            else:
                a,b=marks[n],marks[n-2]
                assert (a,b)==(3 if i==2 else i,3 if j==2 else j)
                score+=score3(a,b)
        score=F(score,[1,2,3][mode])
        assert score<=twins
        scores.append((twins,score))
    print(X,scores)
for X in map(int,sys.argv[1:] or ['100000','300000','1000000','3000000']):trial(X)
