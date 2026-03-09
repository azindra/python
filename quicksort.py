def quicksort(a ,low,high):
    if low<high:
        pivot=a[high]
        i=low-1
        for j in range(low,high):
            if a[j]<=pivot:
                i=i+1
                a[i],a[j]=a[j],a[i]

        a[i+1],a[high]=a[high],a[i+1]
        p=i+1
        quicksort(a,low,p-1)
        quicksort(a,p+1,high)
n=int(input("enter size :"))
a=[]
print("enter elements")
for i in range(n):
    a.append(int(input()))
quicksort(a,0,n-1)
print("aorrted array")
for i in range(n):
    print(a[i],end =" ")