"""
Merge Sort Implementation

Time Complexity:
- Best case: O(n log n)
- Average case: O(n log n)
- Worst case: O(n log n)

Space Complexity:
- O(n) - requires additional array for merging

In-place: No (requires O(n) extra space)
"""


def merge_sort(arr):
    """
    Sorts an array using Merge Sort algorithm.
    
    Args:
        arr: List of comparable elements to be sorted
        
    Returns:
        Sorted list
    """
    if len(arr) <= 1:
        return arr.copy()
    
    # Create a copy to avoid modifying original array
    arr_copy = arr.copy()
    _merge_sort_helper(arr_copy, 0, len(arr_copy) - 1)
    return arr_copy


def _merge_sort_helper(arr, left, right):
    """Helper function for recursive merge sort."""
    if left < right:
        # Find the middle point
        mid = (left + right) // 2
        
        # Sort first and second halves
        _merge_sort_helper(arr, left, mid)
        _merge_sort_helper(arr, mid + 1, right)
        
        # Merge the sorted halves
        _merge(arr, left, mid, right)


def _merge(arr, left, mid, right):
    """
    Merges two subarrays of arr.
    First subarray is arr[left..mid]
    Second subarray is arr[mid+1..right]
    """
    # Create temporary arrays
    n1 = mid - left + 1
    n2 = right - mid
    
    left_arr = [0] * n1
    right_arr = [0] * n2
    
    # Copy data to temporary arrays
    for i in range(n1):
        left_arr[i] = arr[left + i]
    for j in range(n2):
        right_arr[j] = arr[mid + 1 + j]
    
    # Merge the temporary arrays back into arr[left..right]
    i = 0  # Initial index of first subarray
    j = 0  # Initial index of second subarray
    k = left  # Initial index of merged subarray
    
    while i < n1 and j < n2:
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            j += 1
        k += 1
    
    # Copy remaining elements of left_arr[], if any
    while i < n1:
        arr[k] = left_arr[i]
        i += 1
        k += 1
    
    # Copy remaining elements of right_arr[], if any
    while j < n2:
        arr[k] = right_arr[j]
        j += 1
        k += 1

