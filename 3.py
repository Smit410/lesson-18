try:
    number = int(input("please enter a number: "))
    valid = False
    while not valid:
        while number%2 == 0:
            print("bye bye bye bye bye bye bye bye bye bye bye bye bye bye bye bye bye bye bye bye bye ")
            valid = True
except ValueError:
    print("you have not entered a number!")