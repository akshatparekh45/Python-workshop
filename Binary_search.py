#Binary search:
price=[15000,20000,30000,40000,50000,70000]
target=50000

low,high=0,len(price)-1
ans=-1

while low<=high:
    mid=(low+high)//2

    if price[mid]>=target:
        ans=mid
        high=mid-1
    else:
        low=mid+1

print("First product index:",ans)
print("price:",price[ans])