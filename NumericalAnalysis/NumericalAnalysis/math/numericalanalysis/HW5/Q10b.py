import numpy as np
from sys import exit

A = np.array([[0.780, 0.562],[0.912, 0.659]])
b = np.array([0.217, 0.254])
n,m = A.shape
L = np.zeros((n,n))
P = np.eye(n)
v = np.zeros(n)

if n != m:
    print("A is not a square matrix, exiting...")
    exit()

for i in range(n):
    #  find the entry in the lowest n-i entries of the column i with the largest abs value (pivot)
    r = np.argmax(abs(A[i:,i])) + i

    # switch rows accordingly
    A[[i, r],:] = A[[r, i],:]
    P[[i, r],:] = P[[r, i],:]
    L[[i, r],:] = L[[r, i],:]
    b[[i, r]]   = b[[r, i]]

    # from the pivot down divide by the pivot
    for j in np.arange(i,n):
        L[j,i] = A[j,i] / A[i,i]

    for j in np.arange(i+1,n):
        A[j,:] = A[j,:] - L[j,i]*A[i,:]
        b[j] = b[j] - L[j,i]*b[i]

for i in range(n-1,-1,-1):
    v[i]=b[i]
    for j in range(i+1,n):
        v[i] = v[i] - A[i,j]*v[j]
    v[i] = v[i]/A[i,i]

print("v = %s" % v)