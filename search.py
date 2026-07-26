# def binary (arr, target):
#     left, right = 0, len(arr)-1
#     while left <= right:
#         mid = (left + right) // 2
#         if arr[mid] == target :
#             return mid
#         elif arr[mid]<target:
#             left = mid + 1
#         else :
#             right = mid - 1
#     return - 1

# arr = [2,4,6,8,10,12]
# target = 10
# print (binary (arr,target))





def linear (arr, target) :
    for i in range (len(arr)) :
        if arr[i] == target :
            return i
    return -1
arr = [2,4,5,6,7,3,7,5]
target = 7
print("index :" , linear(arr,target))