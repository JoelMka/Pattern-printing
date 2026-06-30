a = "apple"
b = len(a)
for i in range(1,b+1):
    print(" " * (b-i),end=" ")
    for j in range (i):
        print(a[j],end=" ")
    print()
