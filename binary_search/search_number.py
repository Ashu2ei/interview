
# Q--> Search the index of an element in an array
# arr = [1,2,3,4,5,6,7,8,9,10]
# target = 1

# def item_to_search(arr,target,start,end):
#     while(start<=end):
#         mid = (start+end)//2
#         if arr[mid] == target:
#             return mid
#         elif arr[mid]<target:
#             start = mid+1
#         else:
#             end = mid-1
#     return -1
    
# print(item_to_search(arr,target))

##########################################################

# Q-->Find the first OCCURRENCE of an elemen

# arr = [1,2,3,4,5,6,7,8,9,10,10]
# target = 20

def get_first_index_of_target(arr,target):
    first = None
    start = 0
    end = len(arr) - 1

    while(start<=end):
        mid = (start+end) // 2
        if arr[mid]==target:
            first = mid
            end = mid-1
        elif target>arr[mid]:
            start = mid+1
        elif target<arr[mid]:
            end = mid-1
    if first!=None:
        return first
    else:
        return -1

#print(get_first_index_of_target(arr,target))

############################################################

#Q-->get Last OCCURRENCE of an elment
# arr = [1,1,2,3,4,5,6,7,8,9,10,10]
# target = 1

def get_last_index_of_target(arr,target):
    last = None
    start = 0
    end = len(arr) - 1

    while(start<=end):
        mid = (start+end) // 2
        if arr[mid]==target:
            last = mid
            start = mid+1
        elif target<arr[mid]:
            end = mid-1
        elif target>arr[mid]:
            start = mid+1
    if last!=None:
        return last
    else:
        return -1

#print(get_last_index_of_target(arr,target))

####################################################################

#Q--> Find the peak element

# arr = [10,20,50,30,20]

def find_peak_elemnent(arr):
    start = 0
    end = len(arr) -1

    while(start<=end):
        mid= (start+end)//2
        if arr[mid]<arr[mid+1]:
            start = mid+1
        else:
            end = mid-1
    return start
#print(find_peak_elemnent(arr))

############################################################

#Q--> Find the missing element in an array  

#nums = [1,2,3,4,5,6,7,8]

nums =[3,0,1]# [9,6,4,2,3,5,7,0,1]#[3,0,1]
def missingNumber(arr):
    start = 0
    end = len(arr) -1
    diff = 0
    ans = -1
    
    while(start<=end):
        mid = (start+end) // 2
        diff = arr[mid]-mid
        if start==end:
            return 
        elif diff==1:
            start = mid+1
        elif diff!=1:
            ans = mid
            end = mid-1
        elif start==end:
            return arr[mid]
    return ans+1
#print(missingNumber(nums))

####################################



def item_to_search(arr,start,end,target):
    while(start<=end):
        mid = (start+end)//2
        if arr[mid] == target:
            return mid
        elif arr[mid]<target:
            start = mid+1
        else:
            end = mid-1
    return -1
    
# print(item_to_search([1,2,3,4,5],5,0,len(arr)-1))

# arr = [4,5,6,7,0,1,2]#[12,14,16,2,4,6,7,10,11]
# target = 6
def find_the_pivot(arr):
    
    start = 0
    end = len(arr)-1
    first = arr[0]
    while(start<=end):
        mid = (start+end) // 2
        if (start==end):
            return start
        elif arr[mid]>arr[mid+1]:
            return mid
        elif arr[mid]<arr[mid-1]:
            return mid-1
        elif arr[mid]<first:
            end = mid-1
        else:
            start = mid+1
    return -1

# print(find_the_pivot(arr))
#######################################

def search(arr,target):
    pivot_element = find_the_pivot(arr)
    if (target>=arr[0] and target<=arr[pivot_element]):
        ans=  item_to_search(arr,0,pivot_element,target)
    else:
        ans = item_to_search(arr,pivot_element+1,len(arr)-1,target)
    return ans

# arr = [1]#[4,5,6,7,0,1,2]
# target = 1
# print(search(arr,target))




class Solution(object):
    def item_to_search(self,nums,start,end,target):
            while(start<=end):
                mid = (start+end)//2
                if nums[mid] == target:
                    return mid
                elif nums[mid]<target:
                    start = mid+1
                else:
                    end = mid-1
            return -1
    def find_the_pivot(self,nums):
    
        start = 0
        end = len(nums)-1
        first = nums[0]
        while(start<=end):
            mid = (start+end) // 2
            if start == 0 and len(nums)==2:
                a=nums[0]
                b=nums[1]
                if a>b:
                    return 0
                else:
                    return 1
            elif (start==end):
                return start
            elif nums[mid]>nums[mid+1]:
                return mid
            elif nums[mid]<nums[mid-1]: #code break here when input is [1,3])
                return mid-1
            elif nums[mid]<first:
                end = mid-1
            else:
                start = mid+1
        return -1
    def search(self, nums, target):
        pivot_element = self.find_the_pivot(nums)
        if (target>=nums[0] and target<=nums[pivot_element]):
            ans=  self.item_to_search(nums,0,pivot_element,target)
        else:
            ans = self.item_to_search(nums,pivot_element+1,len(nums)-1,target)
        return ans


obj = Solution()
arr = [1,3]
target = 3
# print(obj.search(arr,target))

################################################ SEARCH SPACE MINIMIZATION ###############################

# 1--> search space and predicate function

def mySqrt(x):
    start = 0
    end = x
    ans = None
    while(start<=end):
        mid = (start+end) // 2
        if(mid*mid)==x:
            return mid
        elif(mid*mid>x):
            end = mid-1
        elif(mid*mid<x):
            ans = mid
            start = mid+1
    return ans

# print(mySqrt(50))

###################################################################
 
def find_divide(first,second):
    start = -3
    end = first
    mid = (start+end) // 2
    check = 0
    ans = 0
    while(start<=end):
        mid = (start+end) // 2
        check = mid*second
        if check == first:
            return mid
        elif (check<0) or (mid<0):
            end = mid
            ans = mid
        elif (start == end) and (check<=first):
            return start
        elif check>first:
            ans = mid
            end = mid-1
        else:
            ans = mid
            start = mid+1
    return ans
# print(find_divide(7,-3))
################################
# K-diff Pairs in an Array
class Solution(object):
    def findClosestElements(self, arr, k, x):
        """
        :type arr: List[int]
        :type k: int
        :type x: int
        :rtype: List[int]
        """
        
#obj = Solution()
# print(obj.findClosestElements(1,2,2))
############################################################       