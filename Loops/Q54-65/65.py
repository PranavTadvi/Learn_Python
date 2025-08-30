x = int(input("Enter num X="))
y = int(input("Enter num Y="))
if x==0 and y==0:
    print("Not allowed")
elif x<y:
    for i in range(x,y+1): 
        print(i,end=" ")
elif y<x:
    for i in range(x,y-1,-1):
        print(i,end=" ")

