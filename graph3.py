import random as r
import time as t
import numpy as np
import matplotlib.pyplot as plt
def countingsort(a,p):
    s=len(a)
    o=[0]*s
    c=[0]*10
    for i in range(0,s):
        index=a[i]//p
        c[index%10]+=1
    for i in range(1,10):
        c[i]+=c[i-1]
    i=s-1
    while i>=0:
        index=a[i]//p
        o[c[index%10]-1]=a[i]
        c[index%10]-=1
        i-=1 
    for i in range(0,s):
        a[i]=o[i] 
def radixsort(a):
    m=max(a)
    p=1
    while m//p>0:
        countingsort(a,p)
        p=p*10
    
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
    radixsort(a)  
    e=t.time()
    y.append(np.longdouble(e-s))
    a.sort()
    s=e=0
    s=t.time()
    radixsort(a)  
    e=t.time() 
    x.append(np.longdouble(e-s))
    a.sort(reverse=True)
    s=e=0
    s=t.time()
    radixsort(a)  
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
plt.suptitle('radix sort')
print('for radix sort  at random  input : ',f,'time complexity :',y[f-1])
print('for sradix sort  at ascending  input : ',f,'time complexity :',x[f-1])
print('for radix sort  at descending  input : ',f,'time complexity :',k[f-1])
plt.legend('selectiion')
plt.show()