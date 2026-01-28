#normal for loop
print("1.")
for i in range(20):
    print(i,end=" ")
print("\n")

#using range find odd and even numbers
print("2.")    
for i in range(1,10,2):
    print(i,end=" ")
print("\n")
for i in range(0,10,2):
    print(i,end=" ")
print("\n")

#to print reverse numbers
print("3.")  
for i in range(20,1,-1):
    print(i,end=" ")
print("\n") 

#prints letters seperately
print("4.")  
ch="hani"
for i in ch:
    print(i,end=" ")
print("\n")    

#
print("5.")  
s=["hani","manju","babloo"]
for name in s:
    print(name,end=" ")
print("\n")

#using continue
print("6.")  
for i in range(10):
    if i==7:
        continue
    print(i,end=" ")
print("\n")

#using break
print("7.")  
for i in range(10):
    if i==7:
        break
    print(i,end=" ")
print("\n")

#using pass
print("8.")  
for i in range(10):
    if i==7:
        pass
    print(i,end=" ")
print("\n")    

#prints value line by line by user
print("9.")  
n=int(input("size"))
for i in range(n):
    print(i)
print("\n")

#prints no.of times u want to
print("10.")  
n=int(input("size:"))
for i in range(n):
    n1=int(input("enter value:"))
print(n1)
print("\n")    

#prints array elements
print("11.")  
n=int(input("size:"))
arr=[]
for i in range(n):
    n1=int(input("value:"))
    arr.append(n1)
print(arr)

#write a code which returns index value of the searched element ina na arr/list
n=int(input("enter no of elemnents:"))
arr=[]
for i in range(n):
    val=int(input(f"enter element{i+1}:"))#fstring 
    arr.append(val)
s=int(input("enter search element:"))#number u want from data
found=False
for i in range(len(arr)):
    if arr[i]==s:
        print(s,"found at index",i)
        break
if not found:
    print(s,"not found")
    
#bruteforce method
arr=[]
n=int(input("how many elements you want in an array:"))
for i in range(n):
    val=int(input(f"Enter element{i+1}:"))
    arr.append(val)
is_sorted=True
for i in range(len(arr)-1):
    if arr[i]>arr[i+1]:
        is_sorted=False
        break
if is_sorted:
    print("Array is sorted in ascending order:",arr)
else:
    print("Array is not sorted in ascending order",arr)

