"""
Data Generator Module

Generates different types of test datasets:
- Randomly ordered data
- Sorted data (ascending)
- Reverse ordered data (descending)
"""

import random


class DataGenerator:
    """Generates test datasets for sorting algorithm analysis."""
    
    @staticmethod
    def generate_random(size, min_val=0, max_val=1000000):
        """
        Generates a randomly ordered array.
        
        Args:
            size: Number of elements
            min_val: Minimum value (default: 0)
            max_val: Maximum value (default: 1000000)
            
        Returns:
            List of random integers
        """
        return [random.randint(min_val, max_val) for _ in range(size)]
    
    @staticmethod
    def generate_partially_sorted(size, sorted_ratio=0.7, min_val=0, max_val=1000000):
        """
        Generates a partially sorted array.
        
        Args:
            size: Number of elements
            sorted_ratio: Ratio of sorted elements (default: 0.7)
            min_val: Minimum value (default: 0)
            max_val: Maximum value (default: 1000000)
            
        Returns:
            Partially sorted list
        """
        # Create a sorted array
        sorted_size = int(size * sorted_ratio)
        sorted_part = sorted([random.randint(min_val, max_val) for _ in range(sorted_size)])
        
        # Add random elements
        random_part = [random.randint(min_val, max_val) for _ in range(size - sorted_size)]
        
        # Combine and shuffle slightly
        arr = sorted_part + random_part
        random.shuffle(arr)
        
        return arr
    
    @staticmethod
    def generate_reverse_sorted(size, min_val=0, max_val=1000000):
        """
        Generates a reverse sorted array (descending order).
        
        Args:
            size: Number of elements
            min_val: Minimum value (default: 0)
            max_val: Maximum value (default: 1000000)
            
        Returns:
            Reverse sorted list (descending)
        """
        arr = [random.randint(min_val, max_val) for _ in range(size)]
        return sorted(arr, reverse=True)
    
    @staticmethod
    def generate_sorted(size, min_val=0, max_val=1000000):
        """
        Generates a sorted array (ascending order).
        
        Args:
            size: Number of elements
            min_val: Minimum value (default: 0)
            max_val: Maximum value (default: 1000000)
            
        Returns:
            Sorted list (ascending)
        """
        arr = [random.randint(min_val, max_val) for _ in range(size)]
        return sorted(arr)
    
    @staticmethod
    def generate_all_types(size, min_val=0, max_val=1000000):
        """
        Generates all dataset types for a given size.
        
        Args:
            size: Number of elements
            min_val: Minimum value (default: 0)
            max_val: Maximum value (default: 1000000)
            
        Returns:
            Dictionary with different dataset types
        """
        return {
            'random': DataGenerator.generate_random(size, min_val, max_val),
            'partially_sorted': DataGenerator.generate_partially_sorted(size, min_val=min_val, max_val=max_val),
            'reverse_sorted': DataGenerator.generate_reverse_sorted(size, min_val, max_val)
        }

