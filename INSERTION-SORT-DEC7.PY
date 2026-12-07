#INSERTION SORT
arr=[7,1,4,5,3,2]
for i in range(1,len(arr)):
    curr=arr[i]
    j=i-1
    while j>=0 and curr<arr[j]:
        arr[j+1]=arr[j]
        j=j-1
    arr[j+1]=curr
print(arr)

#INSERTION SORT
arr=[7,12,4,5,10,2,90,25,100]
for i in range(1,len(arr)):
    curr=arr[i]
    j=i-1
    while j>=0 and curr<arr[j]:
        arr[j+1]=arr[j]
        j=j-1
    arr[j+1]=curr
print(arr)