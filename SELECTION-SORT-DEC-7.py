arr=[2,5,7,3,1,9,8,10]
for i in range(len(arr)-1):
    min=i
    for j in range(i+1,len(arr)):
        if arr[j]<arr[min]:
            min=j
    arr[i],arr[min]=arr[min],arr[i]
print(arr)


arr=[23,5,7,100,1,9,55,10]
for i in range(len(arr)-1):
    min=i
    for j in range(i+1,len(arr)):
        if arr[j]<arr[min]:
            min=j
    arr[i],arr[min]=arr[min],arr[i]
print(arr)
