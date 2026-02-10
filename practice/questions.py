import time

sample_dict = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
    "skills": ["Python", "Data Analysis", "Machine Learning"],
    "is_employed": True
}

def outer(func):
    def inner(*args):
        start_time = time.time()
        output = func(*args)
        end_time = time.time()
        time_elasped = end_time - start_time
        print(f"Time taken is {time_elasped:.9f}")
        return output
    return inner

@outer
def all_func(sample_dict):
    
    d1 = {1,2,34}#{"a": 1, "b": 2}
    d2 = {34,2,1}#{"b": 2, "a": 1}

    

    d1 = [1,2,34]
    d2 = [34,2,1]
    #print(d1 == d2)
    d1 = {"a": 1, "b": 2}
    d2 = {"b": 2, "a": 1}
    ['clear', 'copy', 'fromkeys', 'get', 'items', 'keys', 'pop', 'popitem', 'setdefault', 'update', 'values']
    
    all = dict.fromkeys(d1)

    get_value = d1.get('sa', None)

    items_value = d1.items()
    

    keys_value = d1.keys()

    pop_item = d1.pop('a', None)

    #pop_item_value = d1.popitem()


    default_value = d1.setdefault('a', 100)

    d1.update({'z': 10})
    d2.update({'x':2.2})
    
    all_values = d1.values()
    
    # for k,v in d1.items():
    #     print(k,v)

    d3 = d1 | d2
    return d1,d2,d3
# print(all_func(sample_dict))

####################################
def check_rights(arg):
    def outer(func):
        def inner(*args, **kwargs):
            if arg == "admin":
                return func(*args, **kwargs)
            else:
                return "No Admin Rights"
        return inner
    return outer

@check_rights("admi")
def delete_user(user_id):
    return f"{user_id} Has Been Deleted"

# print(delete_user(123))
