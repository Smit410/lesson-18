try:
    n = int(input("please enter a numerator: "))
    d = int(input("please enter a denominater: "))
    q = n/d
    r = n%d
    print("the quotiont is: ", q)
    print("the remainder is: ", r)
except ValueError:
    print("you didn't enter a number!!!!!")
except ZeroDivisionError:
    print("you cant divide by 0!!!!!!!!!!!!!!!!!!!!!")
finally:
    print("the program is finished!!!!!!!!!!!!!!!!!!!!!!!!!")