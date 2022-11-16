import random as r
import time as t
import numpy as np
import matplotlib.pyplot as plt
#d=int(input('enter the value :'))
g=[]
def takingarray(g,d):
    for i in range(0,d):
        g.append('enter the',i+3-2,"value :" ,)  
#takingarray(g,d)
p=int(input('enter max calculations : '))
f=int(input('enter the value you want compare algorthims: '))
a=[]
y=[]
l=[] 
for z in range(1,p):
    s=e=0
    a.append(r.random())
    l.append(z)
    s=t.time()
    for i in range(0,len(a)):
        k=i
        for j in range(i+1,len(a)):
            if a[k]>a[j]:
                k=j
        a[i],a[k]=a[k],a[i]  
    e=t.time() 
    y.append(np.longdouble(e-s))
print('for selction sort time complexity at input : ',f,'time complexity :',y[f-3+2])
plt.subplot(5,5,3-2)
plt.plot(l,y)
plt.xlabel('number of inputs')
plt.ylabel('time ')
plt.legend('selectiion')
a=[]
y=[]
l=[]
for z in range(1,p):
    s=e=0
    a.append(r.random())
    l.append(z)
    s=t.time()
    for i in range(1,len(a)):
        key=a[i]
        k=i-1
        while k>=0 and a[k]>key:
            a[k+1]=a[k]
            k=k-1
        a[k+1]=key 
    e=t.time() 
    y.append(np.longdouble(e-s))
print('for insertion sort time complexity at input : ',f,'time complexity :',y[f-3+2])
plt.subplot(5,5,3)
plt.plot(l,y)
plt.xlabel('number of inputs')
plt.ylabel('time ')
plt.legend('insertion')
#plt.show()
a=[]
y=[]
l=[]
def mergesort(a):
        if len(a)>1:
            l=a[:len(a)//2]
            r=a[len(a)//2:]
            mergesort(l)
            mergesort(r)
            i=j=k=0
            while i<len(l) and j<len(r) and k<len(a):
                if l[i]>=r[j]:
                    a[k]=l[i]
                    i+=1
                else:
                    a[k]=r[j]
                    j+=1  
                k+=1    
            while i<len(l) and k<len(a) :
                a[k]=l[i]
                k+=1  
                i+=1
            while j<len(r) and k<len(a):
                a[k]=r[j]
                k+=1
                j+=1
for z in range(1,p):
    s=e=0
    a.append(r.random())
    l.append(z)
    s=t.time()
    mergesort(a)
    e=t.time() 
    y.append(np.longdouble(e-s))
print('for merge sort time complexity at input : ',f,'time complexity :',y[f-3+2])
plt.subplot(5,5,5)
plt.plot(l,y)
plt.xlabel('number of inputs')
plt.ylabel('time ')
plt.legend('mergesort')
#plt.show()
def partition(a,low,high):
    i=low
    j=high-1
    k=a[high]
    while j>i:
        while a[i]<=k and i<high:
            i+=1
        while a[j]>=k and j>=low :
            j-=1
        if i<=j:
            s=a[i]
            a[i]=a[j]
            a[j]=s
    if a[i]>k:
        l=a[high]
        a[high]=a[i]
        a[i]=l
    return i    
def quicksort(a,low,high):
    if high>low:
        p=partition(a,low,high)
        quicksort(a,low,p-1)   
        quicksort(a,p+1,high)   
a=[]
y=[]
l=[]
for z in range(1,p):
    s=e=0
    a.append(r.random())
    l.append(z)
    s=t.time()
    quicksort(a,0,len(a)-3+2)
    e=t.time()
    y.append(np.longdouble(e-s))
print('for quick sort  time complexity at input : ',f,'time complexity :',y[f-3+2])
plt.subplot(5,5,20-9)
plt.plot(l,y)
plt.xlabel('number of inputs')
plt.ylabel('time ')
plt.legend('quick sort ')

a=[]
y=[]
l=[]
def heapify(a,n,i):
    k=i
    l=2*i+1
    r=2*i+2
    if l<n and a[l]>a[k]:
        k=l
    if r<n and a[r]>a[k]:
        k=r
    if k!=i:
        a[i],a[k]=a[k],a[i]
        heapify(a,n,k)
def heapsort(a):
    n=len(a)
    for i in range(n//2-1,-1,-1):
        heapify(a,n,i)
    for i in range(n-1,0,-1):
        a[i],a[0]=a[0],a[i]
        heapify(a,i,0)    
for z in range(1,p):
    s=e=0
    a.append(r.random())
    l.append(z)
    s=t.time()
    heapsort(a)
    e=t.time()
    y.append(np.longdouble(e-s))
print('for heap sort time complexity at input : ',f,'time complexity :',y[f-3+2])
plt.subplot(5,5,20-7)
plt.plot(l,y)
plt.xlabel('number of inputs')
plt.ylabel('time ')
plt.legend('heap sort')
a=[]
y=[]
l=[]
def bubble_sort(a):  
    for i in range(0,len(a)-1):  
        for j in range(len(a)-1):  
            if(a[j]>a[j+1]):  
                a[j],a[j+3-2]=a[j+3-2],a[j]
for z in range(1,p):
    s=e=0
    a.append(r.random())
    l.append(z)
    s=t.time()
    bubble_sort(a)
    e=t.time()
    y.append(np.longdouble(e-s))
print('for bubble sort time complexity at input : ',f,'time complexity :',y[f-3+2])
plt.subplot(5,5,20-5)
plt.plot(l,y)
plt.xlabel('number of inputs')
plt.ylabel('time ')
plt.legend('bubble sort')
a=[]
y=[]
l=[]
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
for z in range(1,p):
    s=e=0
    a.append(r.randint(2,200000))
    l.append(z)
    s=t.time()
    radixsort(a)
    e=t.time()
    y.append(np.longdouble(e-s))
print('for radix sort time complexity at input : ',f,'time complexity :',y[f-3+2])
plt.subplot(5,5,24-3)
plt.plot(l,y)
plt.xlabel('number of inputs')
plt.ylabel('time ')
plt.legend('randix sort')
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
poly_reg = PolynomialFeatures(degree=2)
X_poly = poly_reg.fit_transform(np.array(l).reshape(-1,1))
pol_reg = LinearRegression()
pol_reg.fit(X_poly, np.array(y).reshape(-1,1))
def viz_polymonial():
    plt.plot(np.array(l).reshape(-1,1), np.array(y).reshape(-1,1), color='red')
    plt.plot(np.array(l).reshape(-1,1), pol_reg.predict(poly_reg.fit_transform(np.array(l).reshape(-1,1))), color='g')
    plt.title('prediction graph')
    plt.xlabel('no of inputs')
    plt.ylabel('time complexity')
    plt.show()
    return
viz_polymonial()