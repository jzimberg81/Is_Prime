# funtion to determine if a number is prime
def is_prime(number):
    # starts with an empty list
    stored = []
    # starts with an empty column
    count = 0
    # starts with a true condition which means the number is prime
    condition = True
    for i in range(number):
        # this logic checks if the int of a number is equal to the number this works because the int function automatically
        # removes all points after a decimal meaning that only whole numbers can be set equal to each other
        if int((number / (i + 1))) == (number / (i + 1)) and i != 0 and i + 1 != number:
            condition = False
            stored.append(str(i + 1) + str(" * ") + str(int(number / (i + 1))))
            count += 1
    # this if else is because of square numbers this first if statement checks if the total number of factors is even
    # if it is it removes the second half of the numbers to avoid redundant numbers
    if count % 2 == 0:
        for i in range(int(count / 2)):
            stored.pop(int(count / 2))
            print(stored[i])
    # this else statement will remove all redundant numbers except the one in the middle
    else:
        for i in range(int((count - 1) / 2)):
            stored.pop(int((count + 1) / 2))
            print(stored[i])
        print(stored[int((count - 1) / 2)])

    # this conition checks if condition is True or False, if true the number must be prime, if false the number is not
    if not condition:
        print("this is not prime")
    else:
        print("this is prime")


is_prime(int(input("what number to check: ")))
