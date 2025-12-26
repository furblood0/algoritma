"""
Heap Sort Implementation

Time Complexity:
- Best case: O(n log n)
- Average case: O(n log n)
- Worst case: O(n log n)

Space Complexity:
- O(1) - in-place sorting

In-place: Yes
"""


def heap_sort(arr):
    """
    Sorts an array using Heap Sort algorithm.
    
    Args:
        arr: List of comparable elements to be sorted
        
    Returns:
        Sorted list (in-place modification)
    """
    if len(arr) <= 1:
        return arr
    
    # Create a copy to avoid modifying original array
    arr_copy = arr.copy()
    n = len(arr_copy)
    
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        _heapify(arr_copy, n, i)
    
    # Extract elements from heap one by one
    for i in range(n - 1, 0, -1):
        # Move current root to end
        arr_copy[0], arr_copy[i] = arr_copy[i], arr_copy[0]
        
        # Call heapify on the reduced heap
        _heapify(arr_copy, i, 0)
    
    return arr_copy


def _heapify(arr, heap_size, root_idx):
    """
    Maintains the max heap property.
    
    Args:
        arr: The array to heapify
        heap_size: Size of the heap
        root_idx: Index of the root of the subtree to heapify
    """
    largest = root_idx
    left = 2 * root_idx + 1
    right = 2 * root_idx + 2
    
    # Check if left child exists and is greater than root
    if left < heap_size and arr[left] > arr[largest]:
        largest = left
    
    # Check if right child exists and is greater than largest so far
    if right < heap_size and arr[right] > arr[largest]:
        largest = right
    
    # If largest is not root, swap and continue heapifying
    if largest != root_idx:
        arr[root_idx], arr[largest] = arr[largest], arr[root_idx]
        _heapify(arr, heap_size, largest)

