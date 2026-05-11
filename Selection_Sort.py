# Selection Sort using Greedy Approach

# Function for Selection Sort
def selection_sort(arr):

    n = len(arr)

    # Traverse through all array elements
    for i in range(n):

        # Assume current index has minimum element
        min_index = i

        # Find the minimum element in remaining unsorted array
        for j in range(i + 1, n):

            if arr[j] < arr[min_index]:
                min_index = j

        # Swap the found minimum element with first element
        arr[i], arr[min_index] = arr[min_index], arr[i]

        # Print array after every pass
        print("Pass", i + 1, ":", arr)


# Main Program
arr = [64, 25, 12, 22, 11]

print("Original Array:")
print(arr)

selection_sort(arr)

print("\nSorted Array:")
print(arr)