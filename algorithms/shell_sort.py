"""
Shell Sort Implementation

Time Complexity:
- Best case: O(n log n) - depends on gap sequence
- Average case: O(n^1.5) - depends on gap sequence
- Worst case: O(n²) - with poor gap sequence

Space Complexity:
- O(1) - in-place sorting

In-place: Yes
"""


def shell_sort(arr):
    """
    Sorts an array using Shell Sort algorithm.
    Uses Knuth's gap sequence: (3^k - 1) / 2
    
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
    
    # Generate gap sequence (Knuth's sequence)
    gap = 1
    while gap < n // 3:
        gap = 3 * gap + 1  # 1, 4, 13, 40, 121, ...
    
    # Start with largest gap and reduce it
    while gap >= 1:
        # Do a gapped insertion sort for this gap size
        for i in range(gap, n):
            # Save arr[i] in temp and make a hole at position i
            temp = arr_copy[i]
            j = i
            
            # Shift earlier gap-sorted elements up until correct location
            while j >= gap and arr_copy[j - gap] > temp:
                arr_copy[j] = arr_copy[j - gap]
                j -= gap
            
            # Put temp in its correct location
            arr_copy[j] = temp
        
        # Reduce gap for next iteration
        gap = gap // 3
    
    return arr_copy

