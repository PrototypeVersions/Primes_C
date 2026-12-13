#!/usr/bin/env python3
"""Symbolic checks; requires SymPy. No analytic prime-pair estimates are assumed."""
from math import comb
from fractions import Fraction as F
import sympy as s
u,v,w=s.symbols('u v w')
b=[1,u,v,w]
T=s.zeros(4)
H=s.zeros(4)
def pair(A,i,j,value): A[i,j]=A[j,i]=value
pair(T,0,1,(13+12*u-4*u*v+6*v-3*v*v+8*w+4*w*w)/12)
pair(T,1,1,(u+v-w-1)*(u+v+w+1))
pair(T,1,3,(u*v+3*u*w+3*v-w*w+7*w-1)/3)
pair(T,2,3,(v+2*w-1)**2/4)
pair(H,0,0,1-2*u*w-v*v-8*v*w-10*w*w)
pair(H,0,1,u+4*u*w+2*v*v+15*v*w+18*w*w)
pair(H,0,2,v-v*v-3*u*w-8*v*w-9*w*w)
pair(H,0,3,w*(1+u+v+w))
pair(H,1,1,(u-2*v-9*w)*(u+2*v+3*w))
pair(H,1,2,(v+3*w)*(u+2*v+3*w))
for A,d in [(T,2),(H,3)]:
    for a in range(d+1):
        for c in range(d-a+1):
            assert s.expand(sum((A[i,j]-b[i]*b[j])*comb(i,a)*comb(j,c) for i in range(4) for j in range(4)))==0
P=s.Matrix(4,4,lambda i,j: 1-i-j+i*j+F(2,3)*(comb(i,2)+comb(j,2)-comb(i,2)*j-i*comb(j,2)))
assert P[0,0]==1 and all(P[i,j]<=0 for i in range(4) for j in range(4) if i+j)
assert s.expand(sum(b[i]*b[j]*P[i,j] for i in range(4) for j in range(4))-(1-s.Rational(2,3)*v-v*v/3-s.Rational(8,3)*v*w-4*w*w))==0
lo_u,hi_u,lo_v,hi_v,hi_w=F(6,5),F(13,10),F(1,4),F(27,80),F(1,256)
y=F(5,9)
assert 2*(y+y**3/3)>lo_u
assert 2*sum(y**j/j for j in [1,3,5,7])+2*y**9/(9*(1-y*y))<hi_u
assert lo_u+lo_v-hi_w-1>0
assert 13+12*lo_u-4*hi_u*hi_v-3*hi_v**2>0
assert (lo_u+3)*lo_v-1>0
assert lo_v*(1-hi_v)-3*hi_u*hi_w-8*hi_v*hi_w-9*hi_w**2>0
assert lo_u-2*hi_v-9*hi_w>0
assert 1-2*hi_u*hi_w-hi_v**2-8*hi_v*hi_w-10*hi_w**2>0
assert 1-F(2,3)*hi_v-hi_v**2/3-F(8,3)*hi_v*hi_w-4*hi_w**2>F(7,10)
print("Exact symbolic identities and rational certificates passed.")
