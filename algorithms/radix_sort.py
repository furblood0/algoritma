"""
Radix Sort Implementation

Time Complexity:
- Best case: O(d * n) where d is the number of digits
- Average case: O(d * n)
- Worst case: O(d * n)

Space Complexity:
- O(n + k) where k is the range of input (10 for base 10)

In-place: No (requires O(n) extra space)
"""


def radix_sort(arr):
    """
    Sorts an array using Radix Sort algorithm.
    Works with non-negative integers.
    
    Args:
        arr: List of non-negative integers to be sorted
        
    Returns:
        Sorted list
    """
    if len(arr) <= 1:
        return arr.copy()
    
    # Check if all elements are non-negative integers
    if not all(isinstance(x, int) and x >= 0 for x in arr):
        raise ValueError("Radix sort requires non-negative integers")
    
    # Create a copy to avoid modifying original array
    arr_copy = arr.copy()
    
    # Find the maximum number to know number of digits
    max_num = max(arr_copy)
    
    # Do counting sort for every digit
    # exp is 10^i where i is current digit number
    exp = 1
    while max_num // exp > 0:
        _counting_sort_by_digit(arr_copy, exp)
        exp *= 10
    
    return arr_copy


def _counting_sort_by_digit(arr, exp):
    """
    Performs counting sort on arr according to the digit
    represented by exp (10^i where i is the digit position).
    """
    n = len(arr)
    output = [0] * n  # Output array
    count = [0] * 10  # Count array for digits 0-9
    
    # Store count of occurrences in count[]
    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1
    
    # Change count[i] so that count[i] contains the actual
    # position of this digit in output[]
    for i in range(1, 10):
        count[i] += count[i - 1]
    
    # Build the output array
    for i in range(n - 1, -1, -1):
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
    
    # Copy the output array to arr[], so that arr[] now
    # contains sorted numbers according to current digit
    for i in range(n):
        arr[i] = output[i]

