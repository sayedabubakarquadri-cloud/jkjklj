def bubblesort(array):
    n=len(array)-1
    while n>=1:
        i=0
        while i<n:
            if array[i]>array[i+1]:
                temp=array[i]
                array[i]=array[i+1]
                array[i+1]=temp
            i+=1
        n=n-1
array1=[2,9,7,3]
bubblesort(array1)
print(array1)

import matplotlib.pyplot as plt
import time
import numpy as np

elements=np.array([i*1000 for i in range(1,10)])
plt.xlabel("List Length")
plt.ylabel("time complexity")
times=[]
for i in range(1,10):
    a=np.random.randint(1000, size=i*1000)
    start=time.time()
    bubblesort(array1)
    end=time.time()
    times.append(value)
    print("Bubblesort sorted",i*1000,"Elements in",end-start,S)
plt.plot(elements,times,label="Bubblesort")
plt.grid()
plt.legend()
plt.show()

