
# --------------------------------------
# RUNNING SUM OF 1D ARRAY
# PREFIX SUM PATTERN IS USED
# --------------------------------------

# This problem is about finding the  Running sum of an array. 

# The running sum of an array is defined as the cumulative sum of the elements in the array.

# This program takes an array of numbers and creates a new list where each element is the cumulative sum of the elements in the original array.

def running_sum(arr: list[int]) -> list[int]:
    sum = 0
    new_list = []
    for i in arr:
        sum += i
        new_list.append(sum)
    return new_list

running_sum([1,2,3,4,5])
print(running_sum([1,2,3,4,5]))  

# arr = [1,2,3,4,5]

# sum = 0

# new_list = []

# for i in arr:
#     sum += i
#     new_list.append(sum)
# print(new_list)
