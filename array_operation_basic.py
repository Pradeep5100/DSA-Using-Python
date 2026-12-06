#Array
from array import *
arr=array('i',[1,2,3,4,5,-1,-3])            #small i : all integer values +ve and -ve
print(arr)


arr=array('I',[1,2,3,4,5])          #capital I : all integer values are +ve
print(arr)

#float datatype
arr=array('f',[1,2,3,4,5])          # f all values are float
print(arr)

arr=array('f',[1,2,3,4,5,6.5])          # f all values are float
print(arr)

#u is used for single character
arr1=array('u',['a','b','c'])
print(arr)

#Accessing the array
print(arr[3])
print(arr[1])

#Insert array
arr=array('f',[1,2,3,4,5])   
arr.insert(0,6)
print(arr)

#Delete array
arr=array('f',[1,2,3,4,5])   
arr.pop(0)
print(arr)

arr=array('f',[1,2,3,4,5])   
arr.pop()
print(arr)

#searching operation
arr=array('I',[1,2,3,4,5])   
a=4
for i in range(0,len(arr)):
    if arr[i]==a:
        print("Element found at index:",i)
        break

arr=array('I',[1,2,3,4,5])   
a=2
for i in range(0,len(arr)):
    if arr[i]==a:
        print("Element found at index:",i)
        break


