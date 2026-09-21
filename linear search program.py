n=int(input("Enter Number Of Elements:"))
arr=list(map(int,input("Enter Elements:").split()))
target=int(input("Enter Element To Search:"))
for i in range(n):
  if arr[i]==target:
    print("Element is found")
    break
else:
  print("Element is not found")
