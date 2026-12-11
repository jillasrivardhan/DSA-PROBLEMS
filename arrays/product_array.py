
# -------------------------------------
# PRODUCT OF ARRAY EXCEPT ITSELF
# -------------------------------------

def product_array(arr):
   new_list = []
   for i in arr:
      mul = 1
      for j in arr:
         if i != j:
            mul *= j
      new_list.append(mul)
   return new_list

print(product_array([1,2,3,4]))




# arr = [1,2,3,4,5]

# new_list = []

# for i in arr:
#    mul = 1
#    for j in arr:
#       if i != j:
#          mul *= j
#    new_list.append(mul)

# print(new_list)
