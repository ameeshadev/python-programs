arr=list(map(int,input("Enter List of Elements:").split()))
target=int(input("Enter Target Elements:"))
low=0
high=len(arr)-1
while low <= high :
  mid=(low+high)//2
  if arr[mid]==target:
    print("Found at index",mid)
    break
  elif arr[mid] < target:
    low=mid+1
  else:
    high=mid-1
else:
  print("Not Found")
