def sol():
    n = 10

    try:
        res = n / 0
    except ZeroDivisionError:
        print("Cannot be divided by zero!")
print(sol())