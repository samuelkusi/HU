from numpy import sin,cos
from matplotlib import pyplot as plt

x0=1
N=8
h = [0]*N
err = [0]*N
for i in range(N):
    h[i]=1/10**i
    err[i]=abs((sin(x0-2*h[i]-8*(sin(x0-h[i]))+8*(sin(x0+h[i]))-sin(x0+2*(h[i])))/h[i]/12-cos(x0)))
    plt.clf()
    plt.loglog(h,err,h,h,h,[i**4 for i in h])
    plt.legend(['error','slope 1','slope 2'],loc='upper right')
    plt.show()
