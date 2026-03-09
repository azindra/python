n=int (input("enter number of elemnts in 1D arry :"))
arr1=[]
key =int(input("ener the element that needs to be searched : "))
print("enter elements : ")
found = False
for i in range(n):
    arr1.append(int(input()))
for i in range(n):

    if arr1[i]==key:
      print("element found at position ",i+1)
      found = True
      break

if not found:
   print("element not found ")
#2d
rows=int(input("enter no of rows"))
cols =int (input("enter no of cols requried"))
arr2=[]
for i in range(rows):
   row=[]
   for j in range (cols):
      row.append(int(input()))
   arr2.append(row)
key = int (input("enter kry :"))
found = False
for i in range(rows):
   for j in range (cols):
      if arr2[i][j]==key:
         print(i+1,j+1)
         found=True
         break
    


