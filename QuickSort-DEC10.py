#QuickSort

import random
def Quicksort(arr):
    if len(arr)<=1:
        return arr
    
    pivot=random.choice(arr)

    left=[]
    for i in arr:
        if i<pivot:
            left.append(i)

    right=[]
    for i in arr:
        if i > pivot:
            right.append(i)

    middle=[]
    for i in arr:
        if i==pivot:
            middle.append(i)

    return Quicksort(left)+middle+Quicksort(right)

arr=[3,2,5,7,9,1,6]
print(Quicksort(arr))

#QUICKSORT 2
def QuickSort(arr1):
    if len(arr1)<=1:
        return arr1

    pivot=random.choice(arr1)

    left1=[i for i in arr1 if i<pivot]
    right1=[i for i in arr1 if i>pivot]
    middle1=[i for i in arr1 if i==pivot]

    return QuickSort(left1)+middle1+QuickSort(right1)

arr1=[1,4,5,3,7,4,9,15,10,28]
qs=QuickSort(arr1)
print("Sorted Array:",qs)


