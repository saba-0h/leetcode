def duplicate(nums):
    finall=[]
    for x in nums:
        if x not in finall:
            finall.append(x)
    return finall

nums=map(int,input().split())
print(*duplicate(nums))