"""
Visualizer Module

Creates visualizations for sorting algorithm performance analysis.
"""

import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import numpy as np
from typing import List, Dict
import os


class Visualizer:
    """Creates performance visualizations."""
    
    def __init__(self, results: List[Dict] = None):
        """
        Initialize visualizer with results.
        
        Args:
            results: List of test result dictionaries
        """
        self.results = results or []
        self.output_dir = 'results'
        os.makedirs(self.output_dir, exist_ok=True)
    
    def plot_time_comparison(self, data_type: str = None, save_path: str = None):
        """
        Plot time comparison for all algorithms.
        
        Args:
            data_type: Filter by data type (optional)
            save_path: Path to save the plot
        """
        # Filter results
        filtered_results = self.results.copy()
        if data_type:
            filtered_results = [r for r in filtered_results if r.get('data_type') == data_type]
        
        # Group by algorithm and size
        algo_data = {}
        for result in filtered_results:
            if 'error' in result:
                continue
            
            algo = result.get('algorithm', 'Unknown')
            size = result.get('size', 0)
            
            if algo not in algo_data:
                algo_data[algo] = {'sizes': [], 'times': []}
            
            algo_data[algo]['sizes'].append(size)
            algo_data[algo]['times'].append(result.get('time_avg', 0))
        
        # Create plot
        plt.figure(figsize=(12, 6))
        
        for algo, data in algo_data.items():
            # Sort by size
            sorted_data = sorted(zip(data['sizes'], data['times']))
            sizes, times = zip(*sorted_data) if sorted_data else ([], [])
            
            plt.plot(sizes, times, marker='o', label=algo.replace('_', ' ').title(), linewidth=2)
        
        plt.xlabel('Data Size', fontsize=12)
        plt.ylabel('Time (seconds)', fontsize=12)
        title = f'Time Comparison ({data_type.replace("_", " ").title() if data_type else "All Types"})'
        plt.title(title, fontsize=14, fontweight='bold')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.xscale('log')
        plt.yscale('log')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        else:
            filename = f'time_comparison_{data_type or "all"}.png'
            plt.savefig(os.path.join(self.output_dir, filename), dpi=300, bbox_inches='tight')
        
        plt.close()
    
    def plot_memory_comparison(self, data_type: str = None, save_path: str = None):
        """
        Plot memory comparison for all algorithms.
        
        Args:
            data_type: Filter by data type (optional)
            save_path: Path to save the plot
        """
        # Filter results
        filtered_results = self.results.copy()
        if data_type:
            filtered_results = [r for r in filtered_results if r.get('data_type') == data_type]
        
        # Group by algorithm and size
        algo_data = {}
        for result in filtered_results:
            if 'error' in result:
                continue
            
            algo = result.get('algorithm', 'Unknown')
            size = result.get('size', 0)
            
            if algo not in algo_data:
                algo_data[algo] = {'sizes': [], 'memories': []}
            
            algo_data[algo]['sizes'].append(size)
            # Support both KB and MB format (convert MB to KB)
            memory = result.get('peak_memory_kb', 0)
            if memory == 0 and 'peak_memory_mb' in result:
                memory = result.get('peak_memory_mb', 0) * 1024  # Convert MB to KB
            algo_data[algo]['memories'].append(memory)
        
        # Create plot
        plt.figure(figsize=(12, 6))
        
        for algo, data in algo_data.items():
            # Sort by size
            sorted_data = sorted(zip(data['sizes'], data['memories']))
            sizes, memories = zip(*sorted_data) if sorted_data else ([], [])
            
            plt.plot(sizes, memories, marker='s', label=algo.replace('_', ' ').title(), linewidth=2)
        
        plt.xlabel('Data Size', fontsize=12)
        plt.ylabel('Memory Usage (KB)', fontsize=12)
        title = f'Memory Comparison ({data_type.replace("_", " ").title() if data_type else "All Types"})'
        plt.title(title, fontsize=14, fontweight='bold')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.xscale('log')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        else:
            filename = f'memory_comparison_{data_type or "all"}.png'
            plt.savefig(os.path.join(self.output_dir, filename), dpi=300, bbox_inches='tight')
        
        plt.close()
    
    def plot_bar_chart(self, metric: str = 'time_avg', size: int = None, save_path: str = None):
        """
        Create bar chart comparing algorithms.
        
        Args:
            metric: Metric to compare ('time_avg' or 'peak_memory_kb')
            size: Filter by size (optional)
            save_path: Path to save the plot
        """
        # Filter results
        filtered_results = self.results.copy()
        if size:
            filtered_results = [r for r in filtered_results if r.get('size') == size]
        
        # Group by algorithm and data type
        algo_data = {}
        for result in filtered_results:
            if 'error' in result or metric not in result:
                continue
            
            algo = result.get('algorithm', 'Unknown')
            data_type = result.get('data_type', 'Unknown')
            
            if algo not in algo_data:
                algo_data[algo] = {}
            
            # Support both KB and MB format for memory
            value = result.get(metric, 0)
            if metric == 'peak_memory_kb' and value == 0:
                # Try old MB format
                if 'peak_memory_mb' in result:
                    value = result.get('peak_memory_mb', 0) * 1024
            elif metric == 'peak_memory_mb':
                # Convert to KB
                value = value * 1024
            
            algo_data[algo][data_type] = value
        
        # Prepare data for plotting
        algorithms = list(algo_data.keys())
        data_types = ['random', 'sorted', 'reverse_sorted']
        
        x = np.arange(len(algorithms))
        width = 0.25
        
        fig, ax = plt.subplots(figsize=(14, 6))
        
        for i, data_type in enumerate(data_types):
            values = [algo_data[algo].get(data_type, 0) for algo in algorithms]
            ax.bar(x + i * width, values, width, label=data_type.replace('_', ' ').title())
        
        ax.set_xlabel('Algorithm', fontsize=12)
        ylabel = 'Time (seconds)' if metric == 'time_avg' else 'Memory (KB)'
        ax.set_ylabel(ylabel, fontsize=12)
        title = f'{ylabel} Comparison'
        if size:
            title += f' (Size: {size})'
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xticks(x + width)
        ax.set_xticklabels([a.replace('_', ' ').title() for a in algorithms], rotation=45, ha='right')
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        else:
            filename = f'bar_chart_{metric}_{size or "all"}.png'
            plt.savefig(os.path.join(self.output_dir, filename), dpi=300, bbox_inches='tight')
        
        plt.close()
    
    def create_all_visualizations(self):
        """Create all standard visualizations."""
        data_types = ['random', 'sorted', 'reverse_sorted']
        
        # Time comparisons
        for data_type in data_types:
            self.plot_time_comparison(data_type=data_type)
        self.plot_time_comparison()  # All types
        
        # Memory comparisons
        for data_type in data_types:
            self.plot_memory_comparison(data_type=data_type)
        self.plot_memory_comparison()  # All types
        
        # Bar charts for different sizes
        sizes = [1000, 10000, 100000]
        for size in sizes:
            if any(r.get('size') == size for r in self.results):
                self.plot_bar_chart('time_avg', size=size)
                self.plot_bar_chart('peak_memory_kb', size=size)
        
        print(f"All visualizations saved to {self.output_dir}/")

