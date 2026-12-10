from typing import List

def read_integers() -> List[int]:
    nums = input()
    nums_string = nums.split(",")
    
    nums_list = []

    for i in nums_string:
        nums_list.append(int(i))
    return nums_list

    # return int(input().split(","))

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
