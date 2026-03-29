import numpy as np
A = np.array([[3.,2.,1.,0.,-1.],[0.,-4.,2.,3.,0.],[10.,6.,-1.,1.,8.],[5.,1.,7.,1.,-3.],[1.,1.,1.,1.,1.]])
n = len(A)
L = np.eye(n)

for i in range(n-1):
    for j in range(i+1,n):
        L[j,i]=A[j,i]/A[i,i]
        for k in range(n):
            A[j,k]=A[j,k]-L[j,i]*A[i,k]

print("L =\n%s" % L)
U=A
print("U =\n%s" % U)
print("LU =\n%s" % (L@U))