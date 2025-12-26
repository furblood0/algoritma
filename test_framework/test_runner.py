"""
Test Runner Module

Coordinates running tests for all algorithms with different datasets.
"""

import json
import os
from typing import Dict, List, Callable
from datetime import datetime

from .data_generator import DataGenerator
from .performance_tester import PerformanceTester


class TestRunner:
    """Runs comprehensive tests on all sorting algorithms."""
    
    def __init__(self, algorithms: Dict[str, Callable]):
        """
        Initialize TestRunner with algorithms to test.
        
        Args:
            algorithms: Dictionary mapping algorithm names to functions
        """
        self.algorithms = algorithms
        self.results = []
    
    def run_test_suite(self, sizes: List[int], data_types: List[str] = None, 
                      iterations: int = 5, save_results: bool = True) -> List[Dict]:
        """
        Runs complete test suite for all algorithms.
        
        Args:
            sizes: List of data sizes to test
            data_types: List of data types ('random', 'sorted', 'reverse_sorted')
            iterations: Number of iterations per test
            save_results: Whether to save results to file
            
        Returns:
            List of test results
        """
        if data_types is None:
            data_types = ['random', 'sorted', 'reverse_sorted']
        
        self.results = []
        
        for size in sizes:
            print(f"\nTesting with size: {size}")
            
            # Generate all data types for this size
            datasets = DataGenerator.generate_all_types(size)
            
            for data_type in data_types:
                if data_type not in datasets:
                    continue
                
                print(f"  Testing {data_type} data...")
                arr = datasets[data_type]
                
                for algo_name, algo_func in self.algorithms.items():
                    print(f"    Running {algo_name}...", end=' ')
                    
                    try:
                        # Skip radix sort for negative numbers or non-integers
                        if algo_name == 'radix_sort':
                            # Ensure all values are non-negative integers
                            arr_copy = [abs(int(x)) for x in arr]
                        else:
                            arr_copy = arr.copy()
                        
                        # Run performance test
                        metrics = PerformanceTester.run_multiple_tests(
                            algo_func, arr_copy, iterations
                        )
                        
                        # Store results
                        result = {
                            'algorithm': algo_name,
                            'data_type': data_type,
                            'size': size,
                            **metrics,
                            'timestamp': datetime.now().isoformat()
                        }
                        
                        self.results.append(result)
                        print(f"✓ ({metrics['time_avg']:.4f}s)")
                        
                    except Exception as e:
                        print(f"✗ Error: {str(e)}")
                        result = {
                            'algorithm': algo_name,
                            'data_type': data_type,
                            'size': size,
                            'error': str(e),
                            'timestamp': datetime.now().isoformat()
                        }
                        self.results.append(result)
        
        if save_results:
            self.save_results()
        
        return self.results
    
    def save_results(self, filename: str = None):
        """
        Saves test results to JSON file.
        
        Args:
            filename: Output filename (default: results/timestamp_results.json)
        """
        if not self.results:
            return
        
        # Create results directory if it doesn't exist
        os.makedirs('results', exist_ok=True)
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"results/test_results_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        
        print(f"\nResults saved to: {filename}")
    
    def load_results(self, filename: str) -> List[Dict]:
        """
        Loads test results from JSON file.
        
        Args:
            filename: Input filename
            
        Returns:
            List of test results
        """
        with open(filename, 'r', encoding='utf-8') as f:
            self.results = json.load(f)
        
        return self.results

