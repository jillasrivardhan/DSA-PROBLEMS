# -------------------------------------------
# FLATTENING AN ARRAY
# -------------------------------------------


def flatten(arr: list[arr]) -> list:
    new = []
    for i in arr:
        if type(i) is list:
            for j in i:
                new.append(j)
        else:
            new.append(i)
    return sorted(new)

print(flatten([12,13,[1,2,3],[3,4,5]]))




# arr = [[1,2,3],[3,4,5]]

# new = []
# for i in arr:
#   if type(i) is list:
#     for j in i:
#       new.append(j)
# print(new)