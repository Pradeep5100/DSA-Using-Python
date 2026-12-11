#Two Pointers
arr=[1,2,3,4,5,6]
h=1
target=int(input("Enter Target:"))
l=0
r=len(arr)-1
while l<r:
    sum=arr[l]+arr[r]
    if sum==target:
        h=0
        print(l,r)
        break

    elif sum<target:
        l=l+1
    elif sum>target:
        r=r-1

if h==1:
    print("No Combination")