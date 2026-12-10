
# ------------------------------------------
# RICHEST CUSTOMER WEALTH PROBLEM
# ------------------------------------------

# This finds the sum of each customer i.e, the inner lists.The highest sum of list becomes the rich customer.

def richest_customer(arr: list[list[int]]) -> int:
    wealth = 0
    for i in arr:
        max_sum = sum(i)
        if max_sum > wealth:
            wealth = max_sum
    return wealth

print(richest_customer([[1,2,3],[4,5,6],[7,8,9]]))


# arr = [[1,2,3],[4,5,6],[7,8,9]]

# sum = 0

# for i in arr:
#    max_sum = 0
#    for j in i:
#       max_sum += j
#       if max_sum > sum:
#          sum = max_sum
# print(sum)


# ------------------------------------------
# APPROACH - 02
# ------------------------------------------

# wealth = 0

# for i in arr:
#    max_sum = sum(i)
#    if max_sum > wealth:
#       wealth = max_sum
# print(wealth)

