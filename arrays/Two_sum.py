
# --------------------------------------------
# Problem: Two Sum II - Input Array Is Sorted
# Difficulty: Easy
# Topic: Array, Two Pointers, Binary Search
# --------------------------------------------


def two_sum(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left < right:
        current_sum = arr[left] + arr[right]
        
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    
    return []  



# arr = [2,7,11,15]

# n = len(arr)

# target = 9

# left = 0
# right = n - 1

# while left < right:
#     current_sum = arr[left] + arr[right]
    
#     if current_sum == target:
#         print([left, right])
#         break
#     elif current_sum < target:
#         left += 1
#     else:
#         right -= 1