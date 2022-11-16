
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
print(np.longdouble(pol_reg.predict(poly_reg. fit_transform([[40000000]]))))
print(np.longdouble(pol_reg.predict(poly_reg. fit_transform([[390]]))))
print(np.longdouble(y[390]))
viz_polymonial()
