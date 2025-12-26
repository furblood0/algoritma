"""
Quick Sort Implementation

Time Complexity:
- Best case: O(n log n)
- Average case: O(n log n)
- Worst case: O(n²)

Space Complexity:
- Best case: O(log n) - recursion stack
- Average case: O(log n)
- Worst case: O(n) - recursion stack

In-place: Yes (with O(log n) to O(n) extra space for recursion)
"""

import sys


def quick_sort(arr):
    """
    Sorts an array using Quick Sort algorithm.
    Uses median-of-three pivot selection to avoid worst-case performance.
    
    Args:
        arr: List of comparable elements to be sorted
        
    Returns:
        Sorted list (in-place modification)
    """
    if len(arr) <= 1:
        return arr
    
    # Increase recursion limit for large arrays to prevent stack overflow
    # Default is usually 1000, we increase it based on array size
    original_limit = sys.getrecursionlimit()
    required_limit = max(original_limit, len(arr) * 2)
    if required_limit > original_limit:
        sys.setrecursionlimit(required_limit)
    
    try:
        # Create a copy to avoid modifying original array
        arr_copy = arr.copy()
        _quick_sort_helper(arr_copy, 0, len(arr_copy) - 1)
        return arr_copy
    finally:
        # Restore original recursion limit
        sys.setrecursionlimit(original_limit)


def _quick_sort_helper(arr, low, high):
    """Helper function for recursive quick sort."""
    if low < high:
        # Partition the array and get pivot index
        pivot_idx = _partition(arr, low, high)
        
        # Recursively sort elements before and after partition
        _quick_sort_helper(arr, low, pivot_idx - 1)
        _quick_sort_helper(arr, pivot_idx + 1, high)


def _median_of_three(arr, low, mid, high):
    """Returns the index of the median of three values."""
    if arr[low] <= arr[mid] <= arr[high] or arr[high] <= arr[mid] <= arr[low]:
        return mid
    elif arr[mid] <= arr[low] <= arr[high] or arr[high] <= arr[low] <= arr[mid]:
        return low
    else:
        return high


def _partition(arr, low, high):
    """
    Partitions the array around a pivot element.
    Uses Lomuto partition scheme with median-of-three pivot selection
    to avoid worst-case performance on sorted/reverse-sorted data.
    """
    # Use median-of-three to choose a better pivot
    mid = (low + high) // 2
    pivot_idx = _median_of_three(arr, low, mid, high)
    
    # Swap pivot to the end
    arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
    pivot = arr[high]
    
    # Index of smaller element (indicates right position of pivot)
    i = low - 1
    
    for j in range(low, high):
        # If current element is smaller than or equal to pivot
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    # Place pivot in correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

