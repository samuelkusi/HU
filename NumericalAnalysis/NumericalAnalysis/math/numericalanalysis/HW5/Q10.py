import numpy as np

A = np.array([[0.780, 0.562],[0.912, 0.659]])
b = np.array([0.217, 0.254])
n = A.shape[1]
L = np.eye(n)
v = np.zeros(n)

for i in range(n-1):
    for j in range(i+1,n):
        L[j,i]=A[j,i]/A[i,i]
        A[j,:]=A[j,:]-L[j,i]*A[i,:]
        b[j] = b[j] - L[j,i]*b[i]

for i in range(n-1,-1,-1):
    v[i]=b[i]
    for j in range(i+1,n):
        v[i] = v[i] - A[i,j]*v[j]
    v[i] = v[i]/A[i,i]

np.set_printoptions(precision=16)
print("v = %s" % v)