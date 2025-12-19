# list = [6, 4, 3, 9, 8, 7, 2,8,4,5,4,2]
# first_highest = 0
# second_highest = 0
# for i in range(0, len(list)):
#     if list[i]> first_highest:
#         second_highest = first_highest
#         first_highest = list[i]
#     elif list[i] > second_highest and list[i] != first_highest:
#         second_highest = list[i]
# print(second_highest)

#
# list = [2, 0, 9, 0, 6, 3, 0, 6, 0]
# count = 0
# for i in range(0, len(list)):
#     if list[i] != 0:
#         list[count] = list[i]
#         count = count + 1
# for j in range(count, len(list)):
#     list.pop()
# print(list)

# list = [0, 1, 0, 3, 0, 2]
# count = 0
# for i in range(0, len(list)):
#     if list[i] != 0:
#         list[count] = list[i]
#         count = count + 1
# for k in range(count, len(list)):
#     list[k] = 0
# print(list)
#
#
# print(list)
# 10101010
# 01010101
# 10101010
# 01010101

# for i in range(1,5):
#     for k in range(0,4):
#       if i % 2 == 0:
#         print("01", end="")
#
#       else:
#           print("10",end="")
#     print("")

arr = [2,4,1,2,4,6,7,6,8,0,8,5,4]
count = 0
new_arr = []
for i in range(0,len(arr)):
    for j in range(0,len(arr)):
        if arr[i] == arr[j]:
            count = count + 1    
    if count == 1:
        new_arr.append(arr[i])
        count = 0
    else:
        count = 0
print(new_arr)       


#__________________
arr1 = []
for i in range(0,len(arr)):
    if arr[i] not in arr1:
        arr1.append(arr[i])

print(arr1)        