"""
Performance Tester Module

Measures time and memory usage of sorting algorithms.
"""

import time
import tracemalloc
import sys
from typing import Callable, Dict, List, Tuple


class PerformanceTester:
    """Measures performance metrics for sorting algorithms."""
    
    @staticmethod
    def measure_time(func: Callable, arr: List) -> float:
        """
        Measures execution time of a function.
        
        Args:
            func: Function to measure
            arr: Input array
            
        Returns:
            Execution time in seconds
        """
        start_time = time.perf_counter()
        result = func(arr)
        end_time = time.perf_counter()
        
        # Verify result is sorted
        if result != sorted(arr):
            raise ValueError(f"Algorithm {func.__name__} did not produce correct result")
        
        return end_time - start_time
    
    @staticmethod
    def measure_memory(func: Callable, arr: List) -> Tuple[float, float]:
        """
        Measures memory usage of a function.
        
        Args:
            func: Function to measure
            arr: Input array
            
        Returns:
            Tuple of (peak_memory_kb, current_memory_kb)
        """
        # Start memory tracking
        tracemalloc.start()
        
        # Execute function
        result = func(arr)
        
        # Get memory statistics
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Convert to KB
        peak_kb = peak / 1024
        current_kb = current / 1024
        
        return peak_kb, current_kb
    
    @staticmethod
    def measure_both(func: Callable, arr: List) -> Dict[str, float]:
        """
        Measures both time and memory usage.
        
        Args:
            func: Function to measure
            arr: Input array
            
        Returns:
            Dictionary with time and memory metrics
        """
        # Measure time
        execution_time = PerformanceTester.measure_time(func, arr)
        
        # Measure memory
        peak_memory, current_memory = PerformanceTester.measure_memory(func, arr)
        
        return {
            'time': execution_time,
            'peak_memory_kb': peak_memory,
            'current_memory_kb': current_memory,
            'size': len(arr)
        }
    
    @staticmethod
    def run_multiple_tests(func: Callable, arr: List, iterations: int = 5) -> Dict[str, float]:
        """
        Runs multiple tests and returns average metrics.
        
        Args:
            func: Function to test
            arr: Input array
            iterations: Number of test iterations (default: 5)
            
        Returns:
            Dictionary with average time and memory metrics
        """
        times = []
        peak_memories = []
        current_memories = []
        
        for _ in range(iterations):
            # Create a fresh copy for each iteration
            arr_copy = arr.copy()
            
            # Measure time
            start_time = time.perf_counter()
            result = func(arr_copy)
            end_time = time.perf_counter()
            
            # Verify result
            if result != sorted(arr):
                raise ValueError(f"Algorithm {func.__name__} did not produce correct result")
            
            times.append(end_time - start_time)
            
            # Measure memory (only once, as it's more consistent)
            if len(peak_memories) == 0:
                tracemalloc.start()
                func(arr.copy())
                current, peak = tracemalloc.get_traced_memory()
                tracemalloc.stop()
                peak_memories.append(peak / 1024)  # Convert to KB
                current_memories.append(current / 1024)  # Convert to KB
        
        return {
            'time_avg': sum(times) / len(times),
            'time_min': min(times),
            'time_max': max(times),
            'peak_memory_kb': peak_memories[0] if peak_memories else 0,
            'current_memory_kb': current_memories[0] if current_memories else 0,
            'size': len(arr),
            'iterations': iterations
        }

