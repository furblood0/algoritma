"""
Main Entry Point

Sorting Algorithms Performance Analysis Project
"""

import sys
from PyQt5.QtWidgets import QApplication

from algorithms import (
    quick_sort,
    heap_sort,
    shell_sort,
    merge_sort,
    radix_sort
)
from gui import MainWindow


def main():
    """Main function to start the application."""
    # Create QApplication
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Define algorithms
    algorithms = {
        'quick_sort': quick_sort,
        'heap_sort': heap_sort,
        'shell_sort': shell_sort,
        'merge_sort': merge_sort,
        'radix_sort': radix_sort
    }
    
    # Create and show main window
    window = MainWindow(algorithms)
    window.run()
    
    # Run application
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

