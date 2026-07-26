def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range (0, len(arr)- i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                
    return arr

arr = [65,87,23 ,98,11,65]
#sorted_arr =bubble_sort(arr)
print("after sorting :", bubble_sort(arr))

# n = len(arr)
# for i in range(n):
#     for j in range(0, n-i-1):