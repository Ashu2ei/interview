# class A:
#     def display():
#         return True
    
# obj = A()

# def display(inst):
#     return inst.display()

# print(display(obj))

def decor(func):
    def inner(*args):
        a, b = args
        if a==0 or b==0:
            return False
        else:
            return func(a,b)
    return inner
@decor
def total(a, b):
    return a + b

# print(total(1,0))
######################

def gen(num):
    while num>=0:
        yield num
        num-=1

# obj = gen(10)
# for i in obj:
#     print(i)

###################

nums = [2, 7, 11, 15]
target = 9

def two_sum(nums, target):
    output = {}

    for num in range(len(nums)):
        if target - nums[num] not in output:
            output[nums[num]] = num
        else:
            return (num, output[target - nums[num]])
# print(two_sum(nums, target))
################################################################################
lst = [4,5,6,7,2,3,11,14]

def even_odd(lst):
    output = []
    for data in lst:
        if data%2==0:
            output.append(data)
            lst.remove(data)
    output.extend(lst)
    return output

# print(even_odd(lst))
############################################################

# data = [1,2,3,4,5,6]
# from functools import reduce
# filter_data = list(filter(lambda x:x%2==0, data))
# mapped_data = reduce(lambda x,y:x*y, data)
# # print(filter_data)
# # print(mapped_data)

# data = ['apple', 'banana']
# output = list(map(lambda x:x[:1:].capitalize()+x[1::],data))
# print(output)

###############################

a = [1, [2, 3, [4, 5]]]
def flat(appe):
    output = []
    for data in appe:
        if isinstance(data, list):
            output.extend(flat(data))
        else:
            output.append(data)
    return output
print(flat(a))