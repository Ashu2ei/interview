def twoSum(nums, target):
    d={}
    for i in range(len(nums)):
        if target-nums[i] not in d:
            d[nums[i]]=i
        else:
            return([i,d[target-nums[i]]])
# print(twoSum([2,7,11,15],18))

def three_sum(nums):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            for k in range(j+1,len(nums)):
                if (nums[i]+nums[j]+nums[k])==0:
                    return i,j,k
print(three_sum([-1, 0, 1, 2, -1, -4]))