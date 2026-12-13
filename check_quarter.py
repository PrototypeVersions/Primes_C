#!/usr/bin/env python3
"""Finite quarter-cutoff checks; standard library only."""
from math import comb, isqrt
import sys

def trial(X):
    prime=bytearray(b'\x01')*(X+1)
    prime[:2]=b'\x00\x00'
    om=bytearray(X+1)
    rough=bytearray(b'\x01')*(X+1)
    sf=bytearray(b'\x01')*(X+1)
    for p in range(2,isqrt(X)+1):
        if prime[p]:
            prime[p*p::p]=bytes((X-p*p)//p+1)
    for p in range(2,X+1):
        if not prime[p]: continue
        if p**4<=X: rough[p::p]=bytes(X//p)
        if p*p<=X: sf[p*p::p*p]=bytes(X//(p*p))
        q=p
        while q<=X:
            for n in range(q,X+1,q): om[n]+=1
            q*=p
    C=[[0]*3 for _ in range(3)]
    for n in range(max(4,X//3+1),2*X//3+1):
        if rough[n] and rough[n-2] and sf[n] and sf[n-2]:
            C[om[n]-1][om[n-2]-1]+=1
    def moment(a,b):
        return sum(C[i][j]*comb(i,a)*comb(j,b) for i in range(3) for j in range(3))
    score2=sum(C[i][j]*(2-2*i-2*j+2*i*j-comb(i,2)-comb(j,2))
               for i in range(3) for j in range(3))
    assert score2==2*(moment(0,0)-moment(1,0)-moment(0,1)+moment(1,1))-moment(2,0)-moment(0,2)
    assert score2<=2*C[0][0]
    print(X,C,'twins',C[0][0],'score',score2/2)

for X in map(int,sys.argv[1:] or ['100000','300000','1000000','3000000']):
    trial(X)
