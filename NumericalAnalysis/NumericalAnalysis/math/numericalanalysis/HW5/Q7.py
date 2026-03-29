import numpy as np
from sys import exit

A = np.array([[3.,2.,1.,0.,-1.],[0.,-4.,2.,3.,0,],[10.,6.,-1.,1.,8.],[5.,1.,7.,1.,-3.],[1.,1.,1.,1.,1.]])
n = len(A)
L = np.eye(n)

[n,m] = A.shape
if n != m:
    print("A is not a square matrix, exiting...")
    exit()

for i in range(n-1):
    for j in range(i+1,n):
        L[j,i]=A[j,i]/A[i,i]
        A[j,:]=A[j,:]-L[j,i]*A[i,:]

print("L =\n%s" % L)
U=A
print("U =\n%s" % U)
print("LU =\n%s" % (L@U))