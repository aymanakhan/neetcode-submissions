def add_two_numbers() -> int:
    new_string = input()
    new_list = new_string.split(",")
    sum = 0

    for i in new_list:
        sum += int(i)
    
    return sum

# def add_numbers() -> int:
#     line = input()
#     string_list = line.split(",")

#     total = 0

#     for num in string_list:
#         total += int(num)

#     return total


# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
