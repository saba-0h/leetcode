def mini(nums):
    fre=0
    for x in nums:
        if x%3!=0:
            fre+=1
    return fre
nums=list(map(int,input().split()))
print(mini(nums))