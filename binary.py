n=int(input("enter no of elemnts"))
arr=[]
key = int(input("enter key : "))
for i in range(n):
    arr.append(int(input()))
left =0
right=n-1
found=False
while(left<=right):
    mid=left+(right-left)//2
    if(arr[mid]==key):
        print("position ",mid+1)
        found = True
        break
    elif arr[mid]<key:
        left=mid+1
    else:
        right=mid-1