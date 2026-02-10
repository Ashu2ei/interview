data  = [1,2,3,4,5]

from functools import reduce

def filter_value(n):
    if n%2==0:
        return n
    else:
        pass

def map_value(n):
    return n*n

def reduce_value(a, b):
    return a + b
filter_output = list(filter(filter_value,data))

mapped_output = list(map(map_value, data))

reduce_output = reduce(reduce_value, data)

# print(filter_output)
# print(mapped_output)
# print(reduce_output)


#######################
lambda_filter = list(filter(lambda x:x%2==0, data))
lambda_map = list(map(lambda x:x*2, data))
lambda_reduce = reduce(lambda x,y:x+y, data)
# print(lambda_filter)
# print(lambda_map)
# print(lambda_reduce)

##############################################################


add_two = lambda x,y:x+y
mul_two = lambda x,y,z:x*y*z
mul_all = reduce(lambda x,y:x*y, data)
single_mul = list(map(lambda x:x*x, data))
print(single_mul)