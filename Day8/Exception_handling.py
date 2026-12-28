def divide(a,b):
    try:
        result = a/b
    except ZeroDivisionError:
        return "You Can not divide by zero"
    except TypeError:
        return "Please give the number only"
    else:
        return round(result,2)
    finally:
        print("Division = a/b")


print(divide(10,20))