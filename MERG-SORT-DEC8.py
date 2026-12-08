#Merg Sort
def mergsort(arr):
    if len(arr)>1:
        middle=len(arr)//2
        left=arr[:middle]
        right=arr[middle:]

        #recursion
        mergsort(left)
        mergsort(right)

        #pointers
        lp=0
        rp=0
        fp=0
        while lp<len(left) and rp<len(right):
            if left[lp]<right[rp]:
                arr[fp]=left[lp]
                lp=lp+1
            else:
                arr[fp]=right[rp]
                rp=rp+1
            fp=fp+1

        while lp<len(left):
            arr[fp]=left[lp]
            fp=fp+1
            lp=lp+1

        while rp<len(right):
            arr[fp]=right[rp]
            fp=fp+1
            rp=rp+1

        
arr=[3,2,4,1]
mergsort(arr)
print(arr)

#MERG SORT
def mergsort(arr):
    if len(arr)>1:
        middle=len(arr)//2
        left=arr[:middle]
        right=arr[middle:]

        #recursion
        mergsort(left)
        mergsort(right)

        #pointers
        lp=0
        rp=0
        fp=0
        while lp<len(left) and rp<len(right):
            if left[lp]<right[rp]:
                arr[fp]=left[lp]
                lp=lp+1
            else:
                arr[fp]=right[rp]
                rp=rp+1
            fp=fp+1

        while lp<len(left):
            arr[fp]=left[lp]
            fp=fp+1
            lp=lp+1

        while rp<len(right):
            arr[fp]=right[rp]
            fp=fp+1
            rp=rp+1

        
arr=[3,2,4,1,5,9,7,10,22,55,100]
mergsort(arr)
print(arr)