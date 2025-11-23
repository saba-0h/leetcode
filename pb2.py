def removes(nums,val):
    k=0
    for x in nums:
        if x!=val:
            nums[k]=x
            k+=1
    return k

nums=list(map(int,input().split()))
val=int(input(""))
print(removes(nums,val))