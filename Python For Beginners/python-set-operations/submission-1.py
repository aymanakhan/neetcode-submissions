from typing import List

def count_unique_words(words: List[str]) -> int:
    # count = 0
    # new_set = set(words)
    # new_list = list(new_set)
    # for elements in new_list:
    #     count += 1
    # return count

    return len(set(words))
        

# do not modify code below this line
print(count_unique_words(["hello", "world", "hello", "goodbye"]))
print(count_unique_words(["hello", "world", "i", "am", "world"]))
print(count_unique_words(["hello", "hello", "hello"]))
print(count_unique_words([]))
