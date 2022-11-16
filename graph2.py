
import random as r
import time as t
import numpy as np
import matplotlib.pyplot as plt
def selectionsort(a):
    for i in range(0,len(a)):
        k=i
        for j in range(i+1,len(a)):
            if a[k]>a[j]:
                k=j
        a[i],a[k]=a[k],a[i]
    return a
p=int(input('enter max calculations : '))
f=int(input('enter the value you want compare algorthims: '))
a=[]
y=[]
l=[]
x=[]
k=[]
for z in range(1,p):
    a.append(r.randint(1,7000))
    l.append(z)
    s=e=0
    s=t.time()
    selectionsort(a)  
    e=t.time()
    y.append(np.longdouble(e-s))
    a.sort()
    s=e=0
    s=t.time()
    selectionsort(a)  
    e=t.time() 
    x.append(np.longdouble(e-s))
    a.sort(reverse=True)
    s=e=0
    s=t.time()
    selectionsort(a)  
    e=t.time() 
    k.append(np.longdouble(e-s))
plt.subplot(1,5,1)
plt.plot(l,y,'g')
plt.xlabel('number of inputs')
plt.ylabel('time ')
plt.title('random input')
plt.subplot(1,5,3)
plt.plot(l,x,'r')
plt.xlabel('number of inputs')
plt.ylabel('time ')
plt.title('ascending input')
plt.subplot(1,5,5)
plt.plot(l,k,'y')
plt.xlabel('number of inputs')
plt.ylabel('time ')
plt.title('descending input')
plt.suptitle('selection sort')
print('for selction sort  at random  input : ',f,'time complexity :',y[f-1])
print('for selction sort  at ascending  input : ',f,'time complexity :',x[f-1])
print('for selction sort  at descending  input : ',f,'time complexity :',k[f-1])
plt.legend('selectiion')
plt.show()
