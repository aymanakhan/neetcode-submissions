def add_two_numbers() -> int:
    new_string = input()
    new_list = new_string.split(",")
    sum = 0

    for i in new_list:
        sum += int(i)
    
    return sum


# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
