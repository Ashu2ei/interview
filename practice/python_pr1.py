def mul_of_2(nums):
    if nums%2==0:
        return nums
    else:
        pass

def find_odd(nums):
    if nums%2 != 0:
        return nums
inp = [x for x in range(1,101)]
odd_data = [x for x in range(1,201)]

data = map(mul_of_2, inp)
out = [x for x in list(data) if x is not None]


odd_data = list(filter(find_odd, odd_data))


###################################################################

odd_num = lambda x: 'Positive' if x > 0 else 'Negative'

# print(odd_num(1))

##################################################################################

def square(num):
    return num * num

data = [1,2,3,4,5,6]
output = list(map(square, data))
# print(output)
#####################################
from functools import reduce
def add_all(a,b):
    return a+b

data = [1, 2, 3]
#out = reduce(lambda x, y: x+y , data)
output = reduce(add_all, data)
#print(output)
###########################################################

def capital(word):
    return word.upper()

data = ['apple', 'banana', 'cherry']
change = list(map(capital, data))
# print(change)

##############################################

def three(word):
    if len(word)>3:
        return word
data = ['apple', 'banana', 'cherry', 'pie']
output = list(filter(three, data))
# print(output)

##########################################################

def product(a, b):
    return a *b 

data  = [1,2,3,4,5]
output = reduce(product, data)
# print(output)

#########################################################
def capital(word):
    return word[:1:].capitalize() + word[1::]

data = ['apple', 'banana']
output = list(map(capital, data))
# print(output)
###############################################################

def prime(num):
    range_num = [x for x in range(2, num)]
    for i in range_num:
        if num%i==0:
            break
        else:
            return (1, num)
data = [x for x  in range(2, 30)]
#output = print(list(filter(prime, data)))

##################################################################

def flat(a, b):
    return a
data = [[1,2],[3,4],[8,9]]
flatten = reduce(flat, data)
# print(flatten)

#########################################################################################

def odd(num):
    if num%2 != 0 :
        return num

def square(num):
    return num**2
data = [1,2,3,4,5,6,7,8,9]
output = list(filter(odd, data))
output = list(map(square, output))
# print(output)
##############################################################################################

data = [1,2,3,4,5,6,7,8,9]
odd_num = list(filter(lambda x:x%2!=0, data ))
output = list(map(lambda x:x**2, odd_num))
# print(output)

######################################################################
data = [{'name': 'alice','age':25},
        {'name': 'Bob', 'age': 17}
        ]
filter_age = list(filter(lambda x:x['age']>18, data))
mapped_person = list(map(lambda x:x['name'].upper(), filter_age))
# print(mapped_person)

########################################################################################

words = ["radar", "apple", "level", "banana", "madam", "python"]
pallindrom = list(filter(lambda x: x==x[::-1], words))
uppder_case = list(map(lambda x:x.upper(), pallindrom))
# print(uppder_case)

#################################################################################################

input = [1,2,2,3,4,5,6,7,7]
# print(list(set(input)))
###################################################
input = 'hello world'

##########################################################

a = [1, [2, 3, [4, 5]]]

def flat(a):
    output = []
    for data in a:
        if isinstance(data, list):
            output.extend(flat(data))
        else:
            output.append(data)
    return output

# print(flat(a))
#############################################################



def decor(func):
    def inner(*args):
        a, b = args
        if a==0 or b==0:
            return False
        else:
            return func(a, b)
    return inner
@decor
def total(a, b):
    return a+b

# print(total(1, 2))

################################################################

def two_sum(nums):
    target = 9
    output = {}
    for num in range(len(nums)):
        if target- nums[num] not in output:
            output[nums[num]] = num
        else:
            return (num,output[target-nums[num]])



# print(two_sum([2,7,11,15]))

###################################################

data = {
    "user": {
        "name": "Ashutosh",
        "location": {"city":"Deoria","state":"Up"}
    },
    #"skills":["Python","SQL"]
}
def flat(nested_dict,parent_key = ''):
    output = {}
    for k,v in nested_dict.items():
        new_key = f"{parent_key}.{k}" if parent_key else k
        if isinstance(v, dict):
            output.update(flat(v, new_key))
        else:
            output[new_key] = v
    return output
# print(flat(data))
#####################################################

def dic():
    data = {'a': 1, 'b': 2, 'c': 3}
    print(data.get('d', 5))
# print(dic()) 

########################################

def check_anagram(str1, str2):
    output = None
    check = list(str1)
    for data in str2:
        if data in check:
            output = True
        else:
            output = False
            break
    return output
print(check_anagram('listen', 'silent'))