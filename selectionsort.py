


def selection_sort(arr): 
    n = len(arr) 
    for i in range(n - 1): 
        # Assume the first element of the unsorted part is the smallest 
        min_index = i 
        for j in range(i + 1, n): 
            # Find the actual smallest element in the unsorted part 
            if arr[j] < arr[min_index]: 
                min_index = j 
         
        # Swap the smallest element with the first element of the unsorted part 
        arr[i], arr[min_index] = arr[min_index], arr[i] 
 
    return arr 
 
# Example usage 
arr = [64, 25, 12, 22, 11] 
print("Original array:", arr) 
sorted_arr = selection_sort(arr) 
print("Sorted array:", sorted_arr) 
 
 
 
 
 
