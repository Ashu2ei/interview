def generate(n):
    while n<=100:
        yield n
        n+=1

# for data in generate(1):
#     print(data)

########################

def batch(batch_size):
    start = 1
    end = start+100
    while batch_size>=1:
        yield list(range(start, end))
        batch_size-=1
        start = end
        end = start+100
#obj = batch(5)
# print(next(obj))
# print(next(obj))

#######################################################

data = {'apple': 10, 'banana': 5, 'cherry': 20}
#Sort a dictionary by value Ascending/Descending order
def sort_dict(input):
    min_value = float('inf')
    for k,v in data.items():
        if v<min_value:
            min_value = v
    return min_value

# print(sort_dict(data))

###############################

input = [1,2, 3, 4, 5]

def sort_list_desc(input):
    # output = []

    # while len(input)>0:
    #     test = input[0]
    #     for i in input:
    #         if i>test:
    #             test = i
    #     output.append(test)
    #     input.remove(test)
    #     test = 0
    my_dict = {'b': 2, 'a': 1, 'c': 3}
    data = {'apple': 10, 'banana': 5, 'cherry': 20}
    print(sorted(data.items()))
    output = dict(sorted(data.items()))
    return output
# print(sort_list_desc(input))


#######################################################################

class A:
    def show(self):
        print("A")

class B:
    def show(self):
        print("B")

class C:
    def show(self):
        print("C")

class D(B, C):
    pass

# obj = D()

# obj.show()

#########################


def valid(value):
   # pair = {')':"(", "}":"{", "]":"["}
    pair={')':'(','}':'{',']':'['}
    all_values = pair.values()
    stack = []
    for i in value:
        if i in all_values:
            stack.append(i)
        else:
            if len(stack)==0:
                return False
            if stack[-1]!=pair.get(i):
                return False
            stack.pop()
    return not stack

# print(valid("([]){}"))



class Solution:
    def lengthOfLongestSubstring(self, s):
        mp = {}
        l = 0
        res = 0

        for r in range(len(s)):
            if s[r] in mp:
                l = max(mp[s[r]] + 1, l)
            mp[s[r]] = r
            res = max(res, r - l + 1)
        return res