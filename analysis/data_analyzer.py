"""
Data Analyzer Module

Analyzes test results and provides statistical insights.
"""

from typing import List, Dict
import json
import os


class DataAnalyzer:
    """Analyzes test results from sorting algorithm tests."""
    
    def __init__(self, results: List[Dict] = None):
        """
        Initialize analyzer with results.
        
        Args:
            results: List of test result dictionaries
        """
        self.results = results or []
    
    def load_results(self, filename: str):
        """
        Load results from JSON file.
        
        Args:
            filename: Path to JSON results file
        """
        with open(filename, 'r', encoding='utf-8') as f:
            self.results = json.load(f)
    
    def get_algorithm_summary(self, algorithm: str) -> Dict:
        """
        Get summary statistics for a specific algorithm.
        
        Args:
            algorithm: Algorithm name
            
        Returns:
            Dictionary with summary statistics
        """
        algo_results = [r for r in self.results if r.get('algorithm') == algorithm]
        
        if not algo_results:
            return {}
        
        times = [r['time_avg'] for r in algo_results if 'time_avg' in r]
        # Support both KB and MB format (convert MB to KB for consistency)
        memories = []
        for r in algo_results:
            if 'peak_memory_kb' in r:
                memories.append(r['peak_memory_kb'])
            elif 'peak_memory_mb' in r:
                memories.append(r['peak_memory_mb'] * 1024)  # Convert MB to KB
        
        return {
            'algorithm': algorithm,
            'total_tests': len(algo_results),
            'avg_time': sum(times) / len(times) if times else 0,
            'min_time': min(times) if times else 0,
            'max_time': max(times) if times else 0,
            'avg_memory': sum(memories) / len(memories) if memories else 0,
            'min_memory': min(memories) if memories else 0,
            'max_memory': max(memories) if memories else 0
        }
    
    def compare_algorithms(self) -> Dict[str, Dict]:
        """
        Compare all algorithms and return comparison data.
        
        Returns:
            Dictionary mapping algorithm names to their statistics
        """
        algorithms = set(r.get('algorithm') for r in self.results if 'algorithm' in r)
        
        comparison = {}
        for algo in algorithms:
            comparison[algo] = self.get_algorithm_summary(algo)
        
        return comparison
    
    def get_results_by_data_type(self, data_type: str) -> List[Dict]:
        """
        Get all results for a specific data type.
        
        Args:
            data_type: Data type ('random', 'sorted', 'reverse_sorted')
            
        Returns:
            List of results for that data type
        """
        return [r for r in self.results if r.get('data_type') == data_type]
    
    def get_results_by_size(self, size: int) -> List[Dict]:
        """
        Get all results for a specific data size.
        
        Args:
            size: Data size
            
        Returns:
            List of results for that size
        """
        return [r for r in self.results if r.get('size') == size]
    
    def get_best_algorithm(self, metric: str = 'time_avg', 
                          data_type: str = None, size: int = None) -> str:
        """
        Find the best performing algorithm for a given metric.
        
        Args:
            metric: Metric to compare ('time_avg', 'peak_memory_kb')
            data_type: Filter by data type (optional)
            size: Filter by size (optional)
            
        Returns:
            Algorithm name with best performance
        """
        filtered_results = self.results.copy()
        
        if data_type:
            filtered_results = [r for r in filtered_results if r.get('data_type') == data_type]
        
        if size:
            filtered_results = [r for r in filtered_results if r.get('size') == size]
        
        # Support both KB and MB format for memory
        if metric == 'peak_memory_kb':
            # Check if metric exists, if not try MB format
            if filtered_results and 'peak_memory_kb' not in filtered_results[0]:
                # Use MB format and convert
                def get_memory_value(x):
                    if 'peak_memory_kb' in x:
                        return x['peak_memory_kb']
                    elif 'peak_memory_mb' in x:
                        return x['peak_memory_mb'] * 1024
                    return float('inf')
                best_result = min(filtered_results, key=lambda x: get_memory_value(x))
            else:
                if not filtered_results or metric not in filtered_results[0]:
                    return None
                best_result = min(filtered_results, key=lambda x: x.get(metric, float('inf')))
        else:
            if not filtered_results or metric not in filtered_results[0]:
                return None
            # Find minimum value (lower is better for both time and memory)
            best_result = min(filtered_results, key=lambda x: x.get(metric, float('inf')))
        
        return best_result.get('algorithm')
    
    def get_performance_table(self) -> List[List]:
        """
        Generate a performance comparison table.
        
        Returns:
            List of rows, each row is [algorithm, data_type, size, time, memory]
        """
        table = []
        for result in self.results:
            if 'error' not in result:
                # Support both KB and MB format
                memory = result.get('peak_memory_kb', 0)
                if memory == 0 and 'peak_memory_mb' in result:
                    memory = result.get('peak_memory_mb', 0) * 1024  # Convert MB to KB
                
                table.append([
                    result.get('algorithm', 'Unknown'),
                    result.get('data_type', 'Unknown'),
                    result.get('size', 0),
                    result.get('time_avg', 0),
                    memory
                ])
        return table
    
    def get_theoretical_complexity(self, algorithm: str) -> Dict[str, str]:
        """
        Get theoretical complexity information for an algorithm.
        
        Args:
            algorithm: Algorithm name
            
        Returns:
            Dictionary with complexity information
        """
        complexities = {
            'quick_sort': {
                'time_best': 'O(n log n)',
                'time_avg': 'O(n log n)',
                'time_worst': 'O(n²)',
                'space': 'O(log n) to O(n)',
                'in_place': 'Yes (with recursion stack)'
            },
            'heap_sort': {
                'time_best': 'O(n log n)',
                'time_avg': 'O(n log n)',
                'time_worst': 'O(n log n)',
                'space': 'O(1)',
                'in_place': 'Yes'
            },
            'shell_sort': {
                'time_best': 'O(n log n)',
                'time_avg': 'O(n^1.5)',
                'time_worst': 'O(n²)',
                'space': 'O(1)',
                'in_place': 'Yes'
            },
            'merge_sort': {
                'time_best': 'O(n log n)',
                'time_avg': 'O(n log n)',
                'time_worst': 'O(n log n)',
                'space': 'O(n)',
                'in_place': 'No'
            },
            'radix_sort': {
                'time_best': 'O(d * n)',
                'time_avg': 'O(d * n)',
                'time_worst': 'O(d * n)',
                'space': 'O(n + k)',
                'in_place': 'No'
            }
        }
        
        return complexities.get(algorithm, {})

