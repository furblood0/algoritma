"""
Main GUI Window - PyQt5

Modern and visually appealing graphical interface for sorting algorithm analysis.
"""

import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QRadioButton, QCheckBox, QSpinBox, QLineEdit,
    QGroupBox, QProgressBar, QTextEdit, QTableWidget, QTableWidgetItem,
    QTabWidget, QMessageBox, QButtonGroup, QFrame, QSizePolicy, QHeaderView,
    QScrollArea
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt5.QtGui import QFont, QColor, QPalette, QIcon, QIntValidator
import threading
from typing import Dict, Callable, List
import json
from datetime import datetime

from test_framework.test_runner import TestRunner
from analysis.visualizer import Visualizer
import matplotlib
matplotlib.use('Qt5Agg')  # Use Qt5 backend for interactive plots
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np


class SelectableCard(QFrame):
    """Modern selectable card widget with hover and selection effects."""
    
    clicked = pyqtSignal()
    
    def __init__(self, text, color="#3498db", parent=None):
        super().__init__(parent)
        self.text = text
        self.color = color
        self.is_selected = False
        self.setFixedHeight(60)
        self.setMinimumWidth(120)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 10, 15, 10)
        
        self.label = QLabel(text)
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("font-size: 14px; font-weight: bold; color: #2c3e50;")
        layout.addWidget(self.label)
        
        self._update_style()
        self.setCursor(Qt.PointingHandCursor)
    
    def mousePressEvent(self, event):
        """Handle mouse click."""
        if event.button() == Qt.LeftButton:
            self.clicked.emit()
        super().mousePressEvent(event)
    
    def set_selected(self, selected):
        """Set selection state."""
        self.is_selected = selected
        self._update_style()
    
    def enterEvent(self, event):
        """Handle mouse enter event."""
        # Hover'da her zaman aynı rengi göster
        self.setStyleSheet(f"""
            SelectableCard {{
                background-color: {self.color};
                border: 2px solid {self.color};
                border-radius: 8px;
            }}
        """)
        self.label.setStyleSheet("""
            font-size: 14px;
            font-weight: bold;
            color: white;
        """)
        super().enterEvent(event)
    
    def leaveEvent(self, event):
        """Handle mouse leave event."""
        self._update_style()
        super().leaveEvent(event)
    
    def _update_style(self):
        """Update card style based on selection state."""
        if self.is_selected:
            # Seçildiğinde aynı renk
            bg_color = self.color
            text_color = "white"
            border_color = self.color
        else:
            # Seçilmediğinde açık gri
            bg_color = "#ecf0f1"
            text_color = "#2c3e50"
            border_color = "#bdc3c7"
        
        self.setStyleSheet(f"""
            SelectableCard {{
                background-color: {bg_color};
                border: 2px solid {border_color};
                border-radius: 8px;
            }}
        """)
        
        self.label.setStyleSheet(f"""
            font-size: 14px;
            font-weight: bold;
            color: {text_color};
        """)


class TestWorker(QThread):
    """Worker thread for running tests without freezing UI."""
    finished = pyqtSignal(list)
    error = pyqtSignal(str)
    progress = pyqtSignal(str)
    
    def __init__(self, test_runner, sizes, data_types, iterations):
        super().__init__()
        self.test_runner = test_runner
        self.sizes = sizes
        self.data_types = data_types
        self.iterations = iterations
        self._is_cancelled = False
    
    def run(self):
        try:
            self.progress.emit("Starting tests...")
            results = self.test_runner.run_test_suite(
                self.sizes, self.data_types, self.iterations, save_results=True
            )
            if not self._is_cancelled:
                self.finished.emit(results)
        except Exception as e:
            if not self._is_cancelled:
                self.error.emit(str(e))
    
    def cancel(self):
        self._is_cancelled = True


class MainWindow(QMainWindow):
    """Main application window with modern PyQt5 interface."""
    
    def __init__(self, algorithms: Dict[str, Callable]):
        super().__init__()
        self.algorithms = algorithms
        self.test_runner = None
        self.worker = None
        self.current_results = []
        
        self._setup_ui()
        self._apply_styles()
    
    def _setup_ui(self):
        """Setup the user interface."""
        self.setWindowTitle("Sorting Algorithms Performance Analysis")
        self.setGeometry(100, 100, 1400, 900)
        
        # Central widget with tabs
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        title = QLabel("Sorting Algorithms Performance Analysis")
        title_font = QFont("Arial", 24, QFont.Bold)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #2c3e50; padding: 10px;")
        main_layout.addWidget(title)
        
        # Create tabs
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #bdc3c7;
                background: white;
                border-radius: 5px;
            }
            QTabBar::tab {
                background: #ecf0f1;
                color: #2c3e50;
                padding: 10px 20px;
                margin-right: 2px;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
            }
            QTabBar::tab:selected {
                background: #3498db;
                color: white;
            }
            QTabBar::tab:hover {
                background: #5dade2;
                color: white;
            }
        """)
        
        # Configuration Tab
        config_tab = self._create_config_tab()
        self.tabs.addTab(config_tab, "⚙️ Configuration")
        
        # Results Tab
        results_tab = self._create_results_tab()
        self.tabs.addTab(results_tab, "📊 Results")
        
        # Visualizations Tab
        viz_tab = self._create_visualizations_tab()
        self.tabs.addTab(viz_tab, "📈 Visualizations")
        
        main_layout.addWidget(self.tabs)
        
        # Status bar
        self.statusBar().showMessage("Ready")
        self.statusBar().setStyleSheet("background-color: #ecf0f1; color: #2c3e50; padding: 5px;")
    
    def _create_config_tab(self):
        """Create configuration tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(20)
        
        # Data Size Section
        size_group = QGroupBox("📏 Data Size")
        size_group.setStyleSheet(self._get_groupbox_style())
        size_layout = QVBoxLayout()
        
        self.size_cards = {}
        # Tüm cardlar için aynı renk
        card_color = "#3498db"
        size_options = [
            ("1000", "1000"),
            ("10.000", "10000"),
            ("100.000", "100000"),
            ("Custom", "custom")
        ]
        
        size_grid = QHBoxLayout()
        size_grid.setSpacing(15)
        
        for i, (label, value) in enumerate(size_options):
            if label == "Custom":
                card = SelectableCard("Custom", card_color)
                card.setMaximumWidth(120)  # Diğer cardlarla aynı genişlik
                self.size_cards[value] = card
                
                # Custom seçildiğinde input'u aktif et
                def make_handler(card_widget):
                    def handler():
                        self._select_size_card(card_widget)
                        self.custom_size_input.setEnabled(card_widget.is_selected)
                    return handler
                
                card.clicked.connect(make_handler(card))
                size_grid.addWidget(card)  # Card'ı direkt ekle
                
                # Input alanı - Custom card'ın yanına
                self.custom_size_input = QLineEdit()
                self.custom_size_input.setPlaceholderText("Enter size...")
                self.custom_size_input.setStyleSheet(self._get_input_style())
                self.custom_size_input.setEnabled(False)
                self.custom_size_input.setFixedWidth(150)  # Genişliği artırdık
                self.custom_size_input.setFixedHeight(60)  # Cardlarla aynı yükseklik
                # Sadece pozitif sayı girişine izin ver
                validator = QIntValidator(1, 999999999, self.custom_size_input)
                self.custom_size_input.setValidator(validator)
                size_grid.addWidget(self.custom_size_input)  # Input'u direkt ekle
            else:
                card = SelectableCard(label, card_color)
                card.setMaximumWidth(120)  # Daha kısa genişlik
                self.size_cards[value] = card
                if i == 0:
                    card.set_selected(True)
                
                def make_handler(card_widget):
                    def handler():
                        self._select_size_card(card_widget)
                    return handler
                
                card.clicked.connect(make_handler(card))
                size_grid.addWidget(card)
        
        size_grid.addStretch()  # Cardları sola hizala
        size_layout.addLayout(size_grid)
        size_group.setLayout(size_layout)
        layout.addWidget(size_group)
        
        # Data Types Section
        data_type_group = QGroupBox("📋 Data Types")
        data_type_group.setStyleSheet(self._get_groupbox_style())
        data_type_layout = QHBoxLayout()
        data_type_layout.setSpacing(15)
        
        self.data_type_cards = {}
        # Tüm cardlar için aynı renk
        card_color = "#3498db"
        data_types = [
            ("random", "🎲 Random"),
            ("partially_sorted", "⬆️ Partially Sorted"),
            ("reverse_sorted", "⬇️ Reverse Sorted")
        ]
        
        for i, (data_type, label) in enumerate(data_types):
            card = SelectableCard(label, card_color)
            self.data_type_cards[data_type] = card
            if i == 0:  # İlk seçenek varsayılan olarak seçili
                card.set_selected(True)
            
            def make_handler(card_widget):
                def handler():
                    self._select_data_type_card(card_widget)
                return handler
            
            card.clicked.connect(make_handler(card))
            data_type_layout.addWidget(card)
        
        data_type_layout.addStretch()
        data_type_group.setLayout(data_type_layout)
        layout.addWidget(data_type_group)
        
        # Algorithms Section
        algo_group = QGroupBox("🔧 Algorithms")
        algo_group.setStyleSheet(self._get_groupbox_style())
        algo_layout = QHBoxLayout()
        algo_layout.setSpacing(15)
        
        self.algo_cards = {}
        algo_colors = {
            'quick_sort': '#e74c3c',
            'heap_sort': '#3498db',
            'shell_sort': '#2ecc71',
            'merge_sort': '#f39c12',
            'radix_sort': '#9b59b6'
        }
        
        for i, algo_name in enumerate(self.algorithms.keys()):
            color = algo_colors.get(algo_name, '#34495e')
            card = SelectableCard(algo_name.replace('_', ' ').title(), color)
            card.setMaximumWidth(160)  # Daha uygun genişlik
            card.set_selected(True)  # Varsayılan olarak tümü seçili
            self.algo_cards[algo_name] = card
            
            def make_handler(card_widget):
                def handler():
                    card_widget.set_selected(not card_widget.is_selected)
                return handler
            
            card.clicked.connect(make_handler(card))
            algo_layout.addWidget(card)
        
        algo_layout.addStretch()  # Cardları sola hizala
        algo_group.setLayout(algo_layout)
        layout.addWidget(algo_group)
        
        # Control Buttons
        button_layout = QHBoxLayout()
        
        self.run_button = QPushButton("▶️ Run Tests")
        self.run_button.setStyleSheet(self._get_button_style("#27ae60", "#2ecc71"))
        self.run_button.clicked.connect(self._run_tests)
        self.run_button.setMinimumHeight(50)
        button_layout.addWidget(self.run_button)
        
        layout.addLayout(button_layout)
        
        layout.addStretch()
        
        return widget
    
    def _create_results_tab(self):
        """Create results tab with detailed table, time complexity comparison, and memory comparison."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(15)
        
        # Detailed Results Table (En üstte)
        table_group = QGroupBox("📋 Detailed Results")
        table_group.setStyleSheet(self._get_groupbox_style())
        table_layout = QVBoxLayout()
        
        self.results_table = QTableWidget()
        self.results_table.setColumnCount(8)
        self.results_table.setHorizontalHeaderLabels([
            "Algorithm", "Data Type", "Size", "Time Avg (s)", "Time Min (s)", 
            "Time Max (s)", "Memory (KB)", "Status"
        ])
        self.results_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                background-color: white;
                gridline-color: #ecf0f1;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QTableWidget::item:selected {
                background-color: #3498db;
                color: white;
            }
            QHeaderView::section {
                background-color: #34495e;
                color: white;
                padding: 8px;
                font-weight: bold;
                border: none;
            }
        """)
        # Sütunları eşit genişlikte yap
        self.results_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table_layout.addWidget(self.results_table)
        table_group.setLayout(table_layout)
        layout.addWidget(table_group)
        
        # Time Complexity Comparison (Ortada)
        time_comparison_group = QGroupBox("⏱️ Time Complexity: Theoretical vs Practical")
        time_comparison_group.setStyleSheet(self._get_groupbox_style())
        time_comparison_layout = QVBoxLayout()
        
        self.time_comparison_table = QTableWidget()
        self.time_comparison_table.setColumnCount(5)
        self.time_comparison_table.setHorizontalHeaderLabels([
            "Algorithm", "Theoretical Best", "Theoretical Avg", "Theoretical Worst", 
            "Practical Avg Time"
        ])
        self.time_comparison_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                background-color: white;
                gridline-color: #ecf0f1;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QTableWidget::item:selected {
                background-color: #3498db;
                color: white;
            }
            QHeaderView::section {
                background-color: #2c3e50;
                color: white;
                padding: 8px;
                font-weight: bold;
                border: none;
            }
        """)
        # Sütunları eşit genişlikte yap
        self.time_comparison_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.time_comparison_table.setMaximumHeight(200)
        time_comparison_layout.addWidget(self.time_comparison_table)
        time_comparison_group.setLayout(time_comparison_layout)
        layout.addWidget(time_comparison_group)
        
        # Memory Comparison (En altta)
        memory_comparison_group = QGroupBox("💾 Memory Usage: Theoretical vs Practical")
        memory_comparison_group.setStyleSheet(self._get_groupbox_style())
        memory_comparison_layout = QVBoxLayout()
        
        self.memory_comparison_table = QTableWidget()
        self.memory_comparison_table.setColumnCount(3)
        self.memory_comparison_table.setHorizontalHeaderLabels([
            "Algorithm", "Theoretical Space Complexity", "Practical Avg Memory (KB)"
        ])
        self.memory_comparison_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                background-color: white;
                gridline-color: #ecf0f1;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QTableWidget::item:selected {
                background-color: #3498db;
                color: white;
            }
            QHeaderView::section {
                background-color: #2c3e50;
                color: white;
                padding: 8px;
                font-weight: bold;
                border: none;
            }
        """)
        # Sütunları eşit genişlikte yap
        self.memory_comparison_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.memory_comparison_table.setMaximumHeight(200)
        memory_comparison_layout.addWidget(self.memory_comparison_table)
        memory_comparison_group.setLayout(memory_comparison_layout)
        layout.addWidget(memory_comparison_group)
        
        return widget
    
    def _create_visualizations_tab(self):
        """Create visualizations tab with categorized tabs for graphs."""
        widget = QWidget()
        main_layout = QVBoxLayout(widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Create inner tab widget for categorizing visualizations
        self.viz_tabs = QTabWidget()
        self.viz_tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #bdc3c7;
                background: white;
                border-radius: 5px;
            }
            QTabBar::tab {
                background: #ecf0f1;
                color: #2c3e50;
                padding: 8px 16px;
                margin-right: 2px;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
                font-size: 12px;
            }
            QTabBar::tab:selected {
                background: #3498db;
                color: white;
            }
            QTabBar::tab:hover {
                background: #5dade2;
                color: white;
            }
        """)
        
        # Time Performance Tab
        self.time_perf_tab, self.time_perf_layout = self._create_viz_subtab()
        self.viz_tabs.addTab(self.time_perf_tab, "⏱️ Time Performance")
        
        # Memory Performance Tab
        self.memory_perf_tab, self.memory_perf_layout = self._create_viz_subtab()
        self.viz_tabs.addTab(self.memory_perf_tab, "💾 Memory Performance")
        
        # Comparison Tab
        self.comparison_tab, self.comparison_layout = self._create_viz_subtab()
        self.viz_tabs.addTab(self.comparison_tab, "📊 Comparisons")
        
        main_layout.addWidget(self.viz_tabs)
        
        return widget
    
    def _create_viz_subtab(self):
        """Create a sub-tab with scrollable area for graphs."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Scroll area for graphs
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: #ecf0f1;
            }
        """)
        
        # Container widget for graphs
        container = QWidget()
        container_layout = QVBoxLayout(container)
        container_layout.setSpacing(30)
        container_layout.setContentsMargins(10, 10, 10, 10)
        
        # Initial message
        info_label = QLabel(
            "📈 Visualizations will appear here after running tests.\n"
            "Run tests in the Configuration tab to see performance graphs."
        )
        info_label.setAlignment(Qt.AlignCenter)
        info_label.setStyleSheet("""
            QLabel {
                color: #7f8c8d;
                font-size: 14px;
                padding: 40px;
                background-color: white;
                border-radius: 5px;
                border: 2px dashed #bdc3c7;
            }
        """)
        container_layout.addWidget(info_label)
        container_layout.addStretch()
        
        scroll.setWidget(container)
        layout.addWidget(scroll)
        
        return widget, container_layout
    
    def _apply_styles(self):
        """Apply modern styling to the application."""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #ecf0f1;
            }
            QGroupBox {
                font-weight: bold;
                font-size: 14px;
                border: 2px solid #bdc3c7;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
    
    def _get_groupbox_style(self):
        """Get style for group boxes."""
        return """
            QGroupBox {
                font-weight: bold;
                font-size: 14px;
                color: #2c3e50;
                border: 2px solid #bdc3c7;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 15px;
                background-color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
                color: #34495e;
            }
        """
    
    def _get_button_style(self, color1, color2):
        """Get style for buttons."""
        return f"""
            QPushButton {{
                background-color: {color1};
                color: white;
                border: none;
                padding: 12px 24px;
                border-radius: 6px;
                font-weight: bold;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {color2};
            }}
            QPushButton:pressed {{
                background-color: {color2};
            }}
            QPushButton:disabled {{
                background-color: #95a5a6;
                color: #7f8c8d;
            }}
        """
    
    def _get_radio_style(self):
        """Get style for radio buttons."""
        return """
            QRadioButton {
                color: #2c3e50;
                font-size: 13px;
                padding: 5px;
            }
            QRadioButton::indicator {
                width: 18px;
                height: 18px;
            }
            QRadioButton::indicator:checked {
                background-color: #3498db;
                border: 2px solid #3498db;
            }
        """
    
    def _get_checkbox_style(self):
        """Get style for checkboxes."""
        return """
            QCheckBox {
                color: #2c3e50;
                font-size: 13px;
                padding: 5px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
            }
            QCheckBox::indicator:checked {
                background-color: #27ae60;
                border: 2px solid #27ae60;
            }
        """
    
    def _get_input_style(self):
        """Get style for input fields."""
        return """
            QLineEdit, QSpinBox {
                border: 2px solid #bdc3c7;
                border-radius: 4px;
                padding: 5px;
                background-color: white;
            }
            QLineEdit:focus, QSpinBox:focus {
                border: 2px solid #3498db;
            }
        """
    
    def _select_size_card(self, selected_card):
        """Handle size card selection (multiple selection allowed)."""
        # Toggle selection (çoklu seçim için)
        if selected_card == self.size_cards.get("custom"):
            # Custom için özel işlem
            if selected_card.is_selected:
                selected_card.set_selected(False)
                self.custom_size_input.setEnabled(False)
            else:
                selected_card.set_selected(True)
                self.custom_size_input.setEnabled(True)
        else:
            # Normal card'lar için toggle
            selected_card.set_selected(not selected_card.is_selected)
            
            # Custom seçili değilse input'u pasif yap
            if not self.size_cards.get("custom", None) or not self.size_cards["custom"].is_selected:
                self.custom_size_input.setEnabled(False)
    
    def _select_data_type_card(self, selected_card):
        """Handle data type card selection."""
        for data_type, card in self.data_type_cards.items():
            if card == selected_card:
                card.set_selected(True)
            else:
                card.set_selected(False)
    
    def _get_selected_sizes(self) -> List[int]:
        """Get selected data sizes (multiple selection allowed)."""
        selected_sizes = []
        
        # Seçili kartları bul
        for value, card in self.size_cards.items():
            if card.is_selected:
                if value == "custom":
                    try:
                        size = int(self.custom_size_input.text())
                        if size <= 0:
                            raise ValueError("Size must be positive")
                        selected_sizes.append(size)
                    except ValueError:
                        QMessageBox.warning(self, "Error", "Please enter a valid custom size")
                        return []
                else:
                    selected_sizes.append(int(value))
        
        return selected_sizes if selected_sizes else None
    
    def _get_selected_data_types(self) -> list:
        """Get selected data type (only one can be selected)."""
        for data_type, card in self.data_type_cards.items():
            if card.is_selected:
                return [data_type]
        return []
    
    def _get_selected_algorithms(self) -> dict:
        """Get selected algorithms."""
        return {name: func for name, func in self.algorithms.items() 
                if self.algo_cards[name].is_selected}
    
    def _run_tests(self):
        """Run tests in a separate thread."""
        # Get parameters
        sizes = self._get_selected_sizes()
        if sizes is None or len(sizes) == 0:
            QMessageBox.warning(self, "Warning", "Please select at least one data size")
            return
        
        data_types = self._get_selected_data_types()
        if not data_types:
            QMessageBox.warning(self, "Warning", "Please select at least one data type")
            return
        
        algorithms = self._get_selected_algorithms()
        if not algorithms:
            QMessageBox.warning(self, "Warning", "Please select at least one algorithm")
            return
        
        iterations = 5  # Varsayılan olarak 5 iterasyon
        
        # Update UI
        self.run_button.setEnabled(False)
        self.statusBar().showMessage("Running tests...")
        
        # Clear previous results
        self.results_table.setRowCount(0)
        self.time_comparison_table.setRowCount(0)
        self.memory_comparison_table.setRowCount(0)
        
        # Create test runner and worker
        self.test_runner = TestRunner(algorithms)
        self.worker = TestWorker(self.test_runner, sizes, data_types, iterations)
        self.worker.finished.connect(self._on_tests_finished)
        self.worker.error.connect(self._on_tests_error)
        self.worker.start()
    
    def _on_tests_finished(self, results):
        """Handle test completion."""
        self.current_results = results
        self._display_results(results)
        self._update_visualizations(results)  # Update visualizations automatically
        self._tests_completed()
        self.statusBar().showMessage(f"Tests completed! {len(results)} results generated.")
        QMessageBox.information(self, "Success", f"Tests completed successfully!\n{len(results)} test results generated.")
    
    def _on_tests_error(self, error_msg):
        """Handle test errors."""
        self._tests_completed()
        QMessageBox.critical(self, "Error", f"Test failed: {error_msg}")
        self.statusBar().showMessage("Test failed")
    
    def _tests_completed(self):
        """Called when tests are completed."""
        self.run_button.setEnabled(True)
    
    def _display_results(self, results: List[Dict]):
        """Display test results in table and update comparison tables."""
        if not results:
            return
        
        from analysis import DataAnalyzer
        analyzer = DataAnalyzer(results)
        
        # Define algorithm order for consistent sorting
        algorithm_order = ['quick_sort', 'heap_sort', 'shell_sort', 'merge_sort', 'radix_sort']
        
        # Sort results by algorithm order, then by data type
        def sort_key(result):
            algo = result.get('algorithm', '')
            data_type = result.get('data_type', '')
            algo_index = algorithm_order.index(algo) if algo in algorithm_order else len(algorithm_order)
            data_type_order = ['random', 'partially_sorted', 'reverse_sorted']
            data_type_index = data_type_order.index(data_type) if data_type in data_type_order else len(data_type_order)
            return (algo_index, data_type_index)
        
        sorted_results = sorted(results, key=sort_key)
        
        # Display detailed results table
        self.results_table.setRowCount(len(sorted_results))
        
        algo_colors = {
            'quick_sort': '#e74c3c',
            'heap_sort': '#3498db',
            'shell_sort': '#2ecc71',
            'merge_sort': '#f39c12',
            'radix_sort': '#9b59b6'
        }
        
        for row, result in enumerate(sorted_results):
            # Algorithm
            algo_item = QTableWidgetItem(result.get('algorithm', 'Unknown').replace('_', ' ').title())
            algo_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
            algo = result.get('algorithm', '')
            if algo in algo_colors:
                algo_item.setForeground(QColor(algo_colors[algo]))
            self.results_table.setItem(row, 0, algo_item)
            
            # Data Type
            data_type_item = QTableWidgetItem(result.get('data_type', 'Unknown').replace('_', ' ').title())
            data_type_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
            self.results_table.setItem(row, 1, data_type_item)
            
            # Size
            size_item = QTableWidgetItem(str(result.get('size', 0)))
            size_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
            self.results_table.setItem(row, 2, size_item)
            
            # Time values
            if 'error' not in result:
                # Time Avg
                time_avg_item = QTableWidgetItem(f"{result.get('time_avg', 0):.6f}")
                time_avg_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                self.results_table.setItem(row, 3, time_avg_item)
                
                # Time Min
                time_min_item = QTableWidgetItem(f"{result.get('time_min', 0):.6f}")
                time_min_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                self.results_table.setItem(row, 4, time_min_item)
                
                # Time Max
                time_max_item = QTableWidgetItem(f"{result.get('time_max', 0):.6f}")
                time_max_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                self.results_table.setItem(row, 5, time_max_item)
                
                # Memory (KB - support both old MB and new KB format)
                memory_value = result.get('peak_memory_kb', result.get('peak_memory_mb', 0) * 1024 if result.get('peak_memory_mb', 0) else 0)
                memory_item = QTableWidgetItem(f"{memory_value:.2f}")
                memory_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                self.results_table.setItem(row, 6, memory_item)
                
                # Status
                status_item = QTableWidgetItem("✓ Success")
                status_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                status_item.setForeground(QColor('#27ae60'))
                self.results_table.setItem(row, 7, status_item)
            else:
                for col in range(3, 7):
                    dash_item = QTableWidgetItem("-")
                    dash_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                    self.results_table.setItem(row, col, dash_item)
                error_item = QTableWidgetItem("✗ Error")
                error_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                error_item.setForeground(QColor('#e74c3c'))
                self.results_table.setItem(row, 7, error_item)
        
        # Highlight en iyi ve en kötü değerler
        self._highlight_extremes_in_results_table(sorted_results)
        
        # Sütunlar zaten eşit genişlikte ayarlandı
        
        # Update time complexity comparison table
        self._update_time_comparison(analyzer, sorted_results)
        
        # Update memory comparison table
        self._update_memory_comparison(analyzer, sorted_results)
    
    def _update_time_comparison(self, analyzer, results: List[Dict]):
        """Update time complexity comparison table."""
        if not results:
            return
        
        # Define algorithm order to match detailed results table
        algorithm_order = ['quick_sort', 'heap_sort', 'shell_sort', 'merge_sort', 'radix_sort']
        
        # Get unique algorithms from results and sort them according to predefined order
        unique_algorithms = set(r.get('algorithm') for r in results if 'algorithm' in r)
        algorithms = [algo for algo in algorithm_order if algo in unique_algorithms]
        # Add any algorithms not in the predefined order (for future extensibility)
        for algo in unique_algorithms:
            if algo not in algorithms:
                algorithms.append(algo)
        
        self.time_comparison_table.setRowCount(len(algorithms))
        
        algo_colors = {
            'quick_sort': '#e74c3c',
            'heap_sort': '#3498db',
            'shell_sort': '#2ecc71',
            'merge_sort': '#f39c12',
            'radix_sort': '#9b59b6'
        }
        
        for row, algo in enumerate(algorithms):
            # Get theoretical complexity
            theoretical = analyzer.get_theoretical_complexity(algo)
            
            # Algorithm name
            algo_item = QTableWidgetItem(algo.replace('_', ' ').title())
            algo_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
            if algo in algo_colors:
                algo_item.setForeground(QColor(algo_colors[algo]))
            self.time_comparison_table.setItem(row, 0, algo_item)
            
            # Theoretical complexities
            best_item = QTableWidgetItem(theoretical.get('time_best', 'N/A'))
            best_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
            self.time_comparison_table.setItem(row, 1, best_item)
            
            avg_item = QTableWidgetItem(theoretical.get('time_avg', 'N/A'))
            avg_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
            self.time_comparison_table.setItem(row, 2, avg_item)
            
            worst_item = QTableWidgetItem(theoretical.get('time_worst', 'N/A'))
            worst_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
            self.time_comparison_table.setItem(row, 3, worst_item)
            
            # Practical average time (from results)
            algo_results = [r for r in results if r.get('algorithm') == algo and 'error' not in r]
            if algo_results:
                avg_time = sum(r.get('time_avg', 0) for r in algo_results) / len(algo_results)
                practical_item = QTableWidgetItem(f"{avg_time:.6f} s")
                practical_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                self.time_comparison_table.setItem(row, 4, practical_item)
            else:
                na_item = QTableWidgetItem("N/A")
                na_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                self.time_comparison_table.setItem(row, 4, na_item)
        
        # Highlight en iyi ve en kötü practical time
        self._highlight_extremes_in_time_comparison()
    
    def _update_memory_comparison(self, analyzer, results: List[Dict]):
        """Update memory comparison table."""
        if not results:
            return
        
        # Define algorithm order to match detailed results table
        algorithm_order = ['quick_sort', 'heap_sort', 'shell_sort', 'merge_sort', 'radix_sort']
        
        # Get unique algorithms from results and sort them according to predefined order
        unique_algorithms = set(r.get('algorithm') for r in results if 'algorithm' in r)
        algorithms = [algo for algo in algorithm_order if algo in unique_algorithms]
        # Add any algorithms not in the predefined order (for future extensibility)
        for algo in unique_algorithms:
            if algo not in algorithms:
                algorithms.append(algo)
        
        self.memory_comparison_table.setRowCount(len(algorithms))
        
        algo_colors = {
            'quick_sort': '#e74c3c',
            'heap_sort': '#3498db',
            'shell_sort': '#2ecc71',
            'merge_sort': '#f39c12',
            'radix_sort': '#9b59b6'
        }
        
        for row, algo in enumerate(algorithms):
            # Get theoretical complexity
            theoretical = analyzer.get_theoretical_complexity(algo)
            
            # Algorithm name
            algo_item = QTableWidgetItem(algo.replace('_', ' ').title())
            algo_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
            if algo in algo_colors:
                algo_item.setForeground(QColor(algo_colors[algo]))
            self.memory_comparison_table.setItem(row, 0, algo_item)
            
            # Theoretical space complexity
            space_item = QTableWidgetItem(theoretical.get('space', 'N/A'))
            space_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
            self.memory_comparison_table.setItem(row, 1, space_item)
            
            # Practical average memory (from results) - KB format
            algo_results = [r for r in results if r.get('algorithm') == algo and 'error' not in r]
            if algo_results:
                # Support both old MB and new KB format
                memory_values = []
                for r in algo_results:
                    if 'peak_memory_kb' in r:
                        memory_values.append(r['peak_memory_kb'])
                    elif 'peak_memory_mb' in r:
                        memory_values.append(r['peak_memory_mb'] * 1024)  # Convert MB to KB
                    else:
                        memory_values.append(0)
                avg_memory = sum(memory_values) / len(memory_values) if memory_values else 0
                practical_item = QTableWidgetItem(f"{avg_memory:.2f} KB")
                practical_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                self.memory_comparison_table.setItem(row, 2, practical_item)
            else:
                na_item = QTableWidgetItem("N/A")
                na_item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                self.memory_comparison_table.setItem(row, 2, na_item)
        
        # Highlight en iyi ve en kötü memory
        self._highlight_extremes_in_memory_comparison()
    
    def _highlight_extremes_in_results_table(self, results: List[Dict]):
        """Highlight best and worst values in detailed results table."""
        if not results:
            return
        
        # Kolonlar: 3=Time Avg, 4=Time Min, 5=Time Max, 6=Memory
        numeric_columns = [3, 4, 5, 6]  # Time Avg, Time Min, Time Max, Memory
        
        for col in numeric_columns:
            values = []
            rows_with_values = []
            
            for row in range(self.results_table.rowCount()):
                item = self.results_table.item(row, col)
                if item and item.text() not in ['-', 'N/A', '']:
                    try:
                        value = float(item.text())
                        values.append(value)
                        rows_with_values.append(row)
                    except ValueError:
                        continue
            
            if not values:
                continue
            
            min_value = min(values)
            max_value = max(values)
            
            # En iyi (sarı) ve en kötü (kırmızı) highlight et
            for idx, row in enumerate(rows_with_values):
                item = self.results_table.item(row, col)
                if item:
                    value = values[idx]
                    if value == min_value:
                        # En iyi - sarı ton
                        item.setBackground(QColor('#fff9c4'))  # Açık sarı
                        item.setForeground(QColor('#856404'))  # Koyu sarı metin
                    elif value == max_value:
                        # En kötü - kırmızı ton
                        item.setBackground(QColor('#f8d7da'))  # Açık kırmızı
                        item.setForeground(QColor('#721c24'))  # Koyu kırmızı metin
    
    def _highlight_extremes_in_time_comparison(self):
        """Highlight best and worst practical time values."""
        if self.time_comparison_table.rowCount() == 0:
            return
        
        col = 4  # Practical Avg Time kolonu
        values = []
        rows_with_values = []
        
        for row in range(self.time_comparison_table.rowCount()):
            item = self.time_comparison_table.item(row, col)
            if item and item.text() not in ['N/A', '']:
                try:
                    # "0.123456 s" formatından sayıyı çıkar
                    text = item.text().replace(' s', '').strip()
                    value = float(text)
                    values.append(value)
                    rows_with_values.append(row)
                except ValueError:
                    continue
        
        if not values:
            return
        
        min_value = min(values)
        max_value = max(values)
        
        for idx, row in enumerate(rows_with_values):
            item = self.time_comparison_table.item(row, col)
            if item:
                value = values[idx]
                if value == min_value:
                    item.setBackground(QColor('#fff9c4'))
                    item.setForeground(QColor('#856404'))
                elif value == max_value:
                    item.setBackground(QColor('#f8d7da'))
                    item.setForeground(QColor('#721c24'))
    
    def _highlight_extremes_in_memory_comparison(self):
        """Highlight best and worst memory values."""
        if self.memory_comparison_table.rowCount() == 0:
            return
        
        col = 2  # Practical Avg Memory kolonu
        values = []
        rows_with_values = []
        
        for row in range(self.memory_comparison_table.rowCount()):
            item = self.memory_comparison_table.item(row, col)
            if item and item.text() not in ['N/A', '']:
                try:
                    # "123.45 KB" formatından sayıyı çıkar
                    text = item.text().replace(' KB', '').strip()
                    value = float(text)
                    values.append(value)
                    rows_with_values.append(row)
                except ValueError:
                    continue
        
        if not values:
            return
        
        min_value = min(values)
        max_value = max(values)
        
        for idx, row in enumerate(rows_with_values):
            item = self.memory_comparison_table.item(row, col)
            if item:
                value = values[idx]
                if value == min_value:
                    item.setBackground(QColor('#fff9c4'))
                    item.setForeground(QColor('#856404'))
                elif value == max_value:
                    item.setBackground(QColor('#f8d7da'))
                    item.setForeground(QColor('#721c24'))
    
    def _update_visualizations(self, results: List[Dict]):
        """Update visualization tab with graphs from results."""
        print(f"DEBUG: _update_visualizations called with {len(results)} results")
        if not results:
            print("DEBUG: No results, returning")
            return
        
        # Clear all sub-tabs
        self._clear_viz_tab(self.time_perf_layout)
        self._clear_viz_tab(self.memory_perf_layout)
        self._clear_viz_tab(self.comparison_layout)
        
        # Use stored layouts directly
        time_layout = self.time_perf_layout
        memory_layout = self.memory_perf_layout
        comparison_layout = self.comparison_layout
        
        print(f"DEBUG: Layouts - time: {time_layout}, memory: {memory_layout}, comparison: {comparison_layout}")
        print(f"DEBUG: Layout checks - time is None: {time_layout is None}, memory is None: {memory_layout is None}, comparison is None: {comparison_layout is None}")
        
        if time_layout is None or memory_layout is None or comparison_layout is None:
            print("DEBUG: Layouts not found (None check), returning")
            return
        
        print("DEBUG: All layouts found, proceeding with graph creation")
        
        print(f"DEBUG: Sample result: {results[0] if results else 'No results'}")
        
        try:
            # Algorithm colors
            algo_colors = {
                'quick_sort': '#e74c3c',
                'heap_sort': '#3498db',
                'shell_sort': '#2ecc71',
                'merge_sort': '#f39c12',
                'radix_sort': '#9b59b6'
            }
            
            algorithm_order = ['quick_sort', 'heap_sort', 'shell_sort', 'merge_sort', 'radix_sort']
            data_types = ['random', 'partially_sorted', 'reverse_sorted']
            
            # ========== TIME PERFORMANCE TAB ==========
            # 1. Time vs Data Size (Line Chart) - Her data type için
            for data_type in data_types:
                if any(r.get('data_type') == data_type for r in results):
                    self._create_time_vs_size_chart(results, data_type, algo_colors, algorithm_order, time_layout)
            
            # 2. Time Comparison (Bar Chart) - Her size ve data type kombinasyonu için
            sizes = sorted(set(r.get('size', 0) for r in results if 'size' in r))
            for size in sizes:
                for data_type in data_types:
                    if any(r.get('size') == size and r.get('data_type') == data_type for r in results):
                        self._create_time_comparison_chart(results, size, data_type, algo_colors, algorithm_order, time_layout)
            
            # ========== MEMORY PERFORMANCE TAB ==========
            # 3. Memory vs Data Size (Line Chart) - Her data type için
            for data_type in data_types:
                if any(r.get('data_type') == data_type for r in results):
                    self._create_memory_vs_size_chart(results, data_type, algo_colors, algorithm_order, memory_layout)
            
            # 4. Memory Comparison (Bar Chart) - Her size ve data type kombinasyonu için
            for size in sizes:
                for data_type in data_types:
                    if any(r.get('size') == size and r.get('data_type') == data_type for r in results):
                        self._create_memory_comparison_chart(results, size, data_type, algo_colors, algorithm_order, memory_layout)
            
            # ========== COMPARISONS TAB ==========
            # 5. Theoretical vs Practical Time
            self._create_theoretical_vs_practical_time(results, algo_colors, algorithm_order, comparison_layout)
            
            # 6. Theoretical vs Practical Memory
            self._create_theoretical_vs_practical_memory(results, algo_colors, algorithm_order, comparison_layout)
            
            # Scroll area'ları en alta kaydır (tüm grafikler görünsün)
            self._scroll_to_bottom(time_layout)
            self._scroll_to_bottom(memory_layout)
            self._scroll_to_bottom(comparison_layout)
            
        except Exception as e:
            import traceback
            error_msg = f"Error creating visualizations: {str(e)}\n\n{traceback.format_exc()}"
            print(error_msg)  # Debug için console'a yazdır
            error_label = QLabel(f"Error creating visualizations: {str(e)}")
            error_label.setStyleSheet("color: #e74c3c; padding: 10px;")
            if time_layout:
                time_layout.addWidget(error_label)
    
    def _clear_viz_tab(self, layout):
        """Clear all widgets from a visualization sub-tab layout."""
        if layout:
            while layout.count():
                child = layout.takeAt(0)
                if child.widget():
                    child.widget().deleteLater()
                elif child.spacerItem():
                    layout.removeItem(child)
    
    def _scroll_to_bottom(self, layout):
        """Scroll the scroll area containing this layout to the bottom."""
        if not layout:
            return
        
        # Find the scroll area
        widget = layout.parent()
        while widget:
            if isinstance(widget, QScrollArea):
                # Scroll to bottom after a short delay to ensure content is rendered
                QTimer.singleShot(100, lambda sa=widget: sa.verticalScrollBar().setValue(sa.verticalScrollBar().maximum()))
                break
            widget = widget.parent()
    
    def _create_time_vs_size_chart(self, results: List[Dict], data_type: str, algo_colors: Dict, algorithm_order: List, layout):
        """Create time vs data size line chart for Time Performance tab."""
        print(f"DEBUG: _create_time_vs_size_chart called for {data_type}, layout: {layout}")
        # Filter results by data type
        filtered = [r for r in results if r.get('data_type') == data_type and 'error' not in r]
        print(f"DEBUG: Filtered results: {len(filtered)}")
        if not filtered:
            print(f"DEBUG: No filtered results for {data_type}")
            return
        
        # Group by algorithm and collect sizes and times
        algo_data = {}
        for algo in algorithm_order:
            algo_results = [r for r in filtered if r.get('algorithm') == algo]
            if algo_results:
                sizes = sorted(set(r.get('size', 0) for r in algo_results))
                times = []
                for size in sizes:
                    size_results = [r for r in algo_results if r.get('size') == size]
                    if size_results:
                        avg_time = sum(r.get('time_avg', 0) for r in size_results) / len(size_results)
                        times.append(avg_time)
                    else:
                        times.append(0)
                algo_data[algo] = {'sizes': sizes, 'times': times}
        
        if not algo_data:
            return
        
        # Create figure
        fig = Figure(figsize=(11, 6))
        ax = fig.add_subplot(111)
        
        # Plot each algorithm
        for algo in algorithm_order:
            if algo in algo_data:
                data = algo_data[algo]
                ax.plot(data['sizes'], data['times'], marker='o', linewidth=2.5, 
                       markersize=6, label=algo.replace('_', ' ').title(), 
                       color=algo_colors.get(algo, '#000000'))
        
        ax.set_xlabel('Data Size', fontsize=12, fontweight='bold')
        ax.set_ylabel('Time (seconds)', fontsize=12, fontweight='bold')
        ax.set_title(f'Time Performance: {data_type.replace("_", " ").title()} Data', 
                     fontsize=14, fontweight='bold', pad=15)
        ax.legend(loc='best', fontsize=10)
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_xscale('log')
        ax.set_yscale('log')
        
        fig.tight_layout()
        canvas = FigureCanvas(fig)
        canvas.setMinimumHeight(600)
        print(f"DEBUG: Adding canvas to layout, layout count before: {layout.count()}")
        layout.addWidget(canvas)
        print(f"DEBUG: Canvas added, layout count after: {layout.count()}")
        # Force update
        canvas.draw()
        layout.update()
        
        # İkinci grafikten sonra scroll area'yı aşağı kaydır
        if layout.count() >= 2:
            # Scroll area'yı bul ve ikinci grafiğe kaydır
            scroll_area = None
            parent = layout.parent()
            while parent:
                if isinstance(parent, QScrollArea):
                    scroll_area = parent
                    break
                parent = parent.parent()
            
            if scroll_area:
                # Scroll area'yı en alta kaydır
                scroll_area.verticalScrollBar().setValue(scroll_area.verticalScrollBar().maximum())
    
    def _create_time_comparison_chart(self, results: List[Dict], size: int, data_type: str, algo_colors: Dict, algorithm_order: List, layout):
        """Create time comparison bar chart for Time Performance tab."""
        # Filter results
        filtered = [r for r in results if r.get('size') == size and r.get('data_type') == data_type and 'error' not in r]
        if not filtered:
            return
        
        algorithms = []
        times = []
        colors = []
        
        for algo in algorithm_order:
            algo_results = [r for r in filtered if r.get('algorithm') == algo]
            if algo_results:
                avg_time = sum(r.get('time_avg', 0) for r in algo_results) / len(algo_results)
                algorithms.append(algo.replace('_', ' ').title())
                times.append(avg_time)
                colors.append(algo_colors.get(algo, '#000000'))
        
        if not algorithms:
            return
        
        # Create figure
        fig = Figure(figsize=(10, 6))
        ax = fig.add_subplot(111)
        
        x = np.arange(len(algorithms))
        bars = ax.bar(x, times, color=colors, alpha=0.8, edgecolor='black', linewidth=1.2)
        
        ax.set_xlabel('Algorithm', fontsize=12, fontweight='bold')
        ax.set_ylabel('Time (seconds)', fontsize=12, fontweight='bold')
        ax.set_title(f'Time Comparison: Size {size:,} - {data_type.replace("_", " ").title()} Data', 
                     fontsize=14, fontweight='bold', pad=15)
        ax.set_xticks(x)
        ax.set_xticklabels(algorithms, rotation=45, ha='right', fontsize=10)
        ax.grid(True, alpha=0.3, axis='y', linestyle='--')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.6f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        fig.tight_layout()
        canvas = FigureCanvas(fig)
        canvas.setMinimumHeight(500)
        print(f"DEBUG: Adding canvas to layout, layout count before: {layout.count()}")
        layout.addWidget(canvas)
        print(f"DEBUG: Canvas added, layout count after: {layout.count()}")
        # Force update
        canvas.draw()
        layout.update()
        
        # İkinci grafikten sonra scroll area'yı aşağı kaydır
        if layout.count() >= 2:
            # Scroll area'yı bul ve ikinci grafiğe kaydır
            scroll_area = None
            parent = layout.parent()
            while parent:
                if isinstance(parent, QScrollArea):
                    scroll_area = parent
                    break
                parent = parent.parent()
            
            if scroll_area:
                # Scroll area'yı en alta kaydır
                scroll_area.verticalScrollBar().setValue(scroll_area.verticalScrollBar().maximum())
    
    def _create_memory_vs_size_chart(self, results: List[Dict], data_type: str, algo_colors: Dict, algorithm_order: List, layout):
        """Create memory vs data size line chart for Memory Performance tab."""
        print(f"DEBUG: _create_memory_vs_size_chart called for {data_type}")
        # Filter results by data type
        filtered = [r for r in results if r.get('data_type') == data_type and 'error' not in r]
        print(f"DEBUG: Filtered results: {len(filtered)}")
        if not filtered:
            return
        
        # Group by algorithm
        algo_data = {}
        for algo in algorithm_order:
            algo_results = [r for r in filtered if r.get('algorithm') == algo]
            print(f"DEBUG: {algo} has {len(algo_results)} results")
            if algo_results:
                sizes = sorted(set(r.get('size', 0) for r in algo_results))
                memories = []
                for size in sizes:
                    size_results = [r for r in algo_results if r.get('size') == size]
                    if size_results:
                        memory_values = []
                        for r in size_results:
                            mem = r.get('peak_memory_kb', 0)
                            if mem == 0 and 'peak_memory_mb' in r:
                                mem = r.get('peak_memory_mb', 0) * 1024
                            memory_values.append(mem)
                        avg_memory = sum(memory_values) / len(memory_values) if memory_values else 0
                        memories.append(avg_memory)
                    else:
                        memories.append(0)
                algo_data[algo] = {'sizes': sizes, 'memories': memories}
        
        if not algo_data:
            return
        
        # Create figure
        fig = Figure(figsize=(11, 6))
        ax = fig.add_subplot(111)
        
        plotted_count = 0
        for algo in algorithm_order:
            if algo in algo_data:
                data = algo_data[algo]
                print(f"DEBUG: Plotting {algo} with {len(data['sizes'])} data points: sizes={data['sizes']}, memories={data['memories']}")
                ax.plot(data['sizes'], data['memories'], marker='s', linewidth=2.5, 
                       markersize=6, label=algo.replace('_', ' ').title(), 
                       color=algo_colors.get(algo, '#000000'))
                plotted_count += 1
        
        print(f"DEBUG: Total algorithms plotted: {plotted_count} out of {len(algorithm_order)}")
        
        ax.set_xlabel('Data Size', fontsize=12, fontweight='bold')
        ax.set_ylabel('Memory Usage (KB)', fontsize=12, fontweight='bold')
        ax.set_title(f'Memory Usage: {data_type.replace("_", " ").title()} Data', 
                     fontsize=14, fontweight='bold', pad=15)
        ax.legend(loc='best', fontsize=10)
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.set_xscale('log')
        
        fig.tight_layout()
        canvas = FigureCanvas(fig)
        canvas.setMinimumHeight(500)
        print(f"DEBUG: Adding canvas to layout, layout count before: {layout.count()}")
        layout.addWidget(canvas)
        print(f"DEBUG: Canvas added, layout count after: {layout.count()}")
        # Force update
        canvas.draw()
        layout.update()
        
        # İkinci grafikten sonra scroll area'yı aşağı kaydır
        if layout.count() >= 2:
            # Scroll area'yı bul ve ikinci grafiğe kaydır
            scroll_area = None
            parent = layout.parent()
            while parent:
                if isinstance(parent, QScrollArea):
                    scroll_area = parent
                    break
                parent = parent.parent()
            
            if scroll_area:
                # Scroll area'yı en alta kaydır
                scroll_area.verticalScrollBar().setValue(scroll_area.verticalScrollBar().maximum())
    
    def _create_memory_comparison_chart(self, results: List[Dict], size: int, data_type: str, algo_colors: Dict, algorithm_order: List, layout):
        """Create memory comparison bar chart for Memory Performance tab."""
        # Filter results
        filtered = [r for r in results if r.get('size') == size and r.get('data_type') == data_type and 'error' not in r]
        if not filtered:
            return
        
        algorithms = []
        memories = []
        colors = []
        
        for algo in algorithm_order:
            algo_results = [r for r in filtered if r.get('algorithm') == algo]
            if algo_results:
                memory_values = []
                for r in algo_results:
                    mem = r.get('peak_memory_kb', 0)
                    if mem == 0 and 'peak_memory_mb' in r:
                        mem = r.get('peak_memory_mb', 0) * 1024
                    memory_values.append(mem)
                avg_memory = sum(memory_values) / len(memory_values) if memory_values else 0
                algorithms.append(algo.replace('_', ' ').title())
                memories.append(avg_memory)
                colors.append(algo_colors.get(algo, '#000000'))
        
        if not algorithms:
            return
        
        # Create figure
        fig = Figure(figsize=(10, 6))
        ax = fig.add_subplot(111)
        
        x = np.arange(len(algorithms))
        bars = ax.bar(x, memories, color=colors, alpha=0.8, edgecolor='black', linewidth=1.2)
        
        ax.set_xlabel('Algorithm', fontsize=12, fontweight='bold')
        ax.set_ylabel('Memory Usage (KB)', fontsize=12, fontweight='bold')
        ax.set_title(f'Memory Comparison: Size {size:,} - {data_type.replace("_", " ").title()} Data', 
                     fontsize=14, fontweight='bold', pad=15)
        ax.set_xticks(x)
        ax.set_xticklabels(algorithms, rotation=45, ha='right', fontsize=10)
        ax.grid(True, alpha=0.3, axis='y', linestyle='--')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.2f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        fig.tight_layout()
        canvas = FigureCanvas(fig)
        canvas.setMinimumHeight(500)
        print(f"DEBUG: Adding canvas to layout, layout count before: {layout.count()}")
        layout.addWidget(canvas)
        print(f"DEBUG: Canvas added, layout count after: {layout.count()}")
        # Force update
        canvas.draw()
        layout.update()
        
        # İkinci grafikten sonra scroll area'yı aşağı kaydır
        if layout.count() >= 2:
            # Scroll area'yı bul ve ikinci grafiğe kaydır
            scroll_area = None
            parent = layout.parent()
            while parent:
                if isinstance(parent, QScrollArea):
                    scroll_area = parent
                    break
                parent = parent.parent()
            
            if scroll_area:
                # Scroll area'yı en alta kaydır
                scroll_area.verticalScrollBar().setValue(scroll_area.verticalScrollBar().maximum())
    
    def _create_theoretical_vs_practical_time(self, results: List[Dict], algo_colors: Dict, algorithm_order: List, layout):
        """Create theoretical vs practical time comparison chart."""
        algorithms = []
        practical_times = []
        colors = []
        
        for algo in algorithm_order:
            algo_results = [r for r in results if r.get('algorithm') == algo and 'error' not in r]
            if algo_results:
                avg_time = sum(r.get('time_avg', 0) for r in algo_results) / len(algo_results)
                algorithms.append(algo.replace('_', ' ').title())
                practical_times.append(avg_time)
                colors.append(algo_colors.get(algo, '#000000'))
        
        if not algorithms:
            return
        
        fig = Figure(figsize=(11, 6))
        ax = fig.add_subplot(111)
        
        x = np.arange(len(algorithms))
        bars = ax.bar(x, practical_times, color=colors, alpha=0.8, edgecolor='black', linewidth=1.2)
        
        ax.set_xlabel('Algorithm', fontsize=12, fontweight='bold')
        ax.set_ylabel('Practical Average Time (seconds)', fontsize=12, fontweight='bold')
        ax.set_title('Theoretical vs Practical: Time Complexity', fontsize=14, fontweight='bold', pad=15)
        ax.set_xticks(x)
        ax.set_xticklabels(algorithms, rotation=45, ha='right', fontsize=10)
        ax.grid(True, alpha=0.3, axis='y', linestyle='--')
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.6f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        fig.tight_layout()
        canvas = FigureCanvas(fig)
        canvas.setMinimumHeight(500)
        print(f"DEBUG: Adding canvas to layout, layout count before: {layout.count()}")
        layout.addWidget(canvas)
        print(f"DEBUG: Canvas added, layout count after: {layout.count()}")
        # Force update
        canvas.draw()
        layout.update()
        
        # İkinci grafikten sonra scroll area'yı aşağı kaydır
        if layout.count() >= 2:
            # Scroll area'yı bul ve ikinci grafiğe kaydır
            scroll_area = None
            parent = layout.parent()
            while parent:
                if isinstance(parent, QScrollArea):
                    scroll_area = parent
                    break
                parent = parent.parent()
            
            if scroll_area:
                # Scroll area'yı en alta kaydır
                scroll_area.verticalScrollBar().setValue(scroll_area.verticalScrollBar().maximum())
    
    def _create_theoretical_vs_practical_memory(self, results: List[Dict], algo_colors: Dict, algorithm_order: List, layout):
        """Create theoretical vs practical memory comparison chart."""
        algorithms = []
        practical_memories = []
        colors = []
        
        for algo in algorithm_order:
            algo_results = [r for r in results if r.get('algorithm') == algo and 'error' not in r]
            if algo_results:
                memory_values = []
                for r in algo_results:
                    mem = r.get('peak_memory_kb', 0)
                    if mem == 0 and 'peak_memory_mb' in r:
                        mem = r.get('peak_memory_mb', 0) * 1024
                    memory_values.append(mem)
                avg_memory = sum(memory_values) / len(memory_values) if memory_values else 0
                algorithms.append(algo.replace('_', ' ').title())
                practical_memories.append(avg_memory)
                colors.append(algo_colors.get(algo, '#000000'))
        
        if not algorithms:
            return
        
        fig = Figure(figsize=(11, 6))
        ax = fig.add_subplot(111)
        
        x = np.arange(len(algorithms))
        bars = ax.bar(x, practical_memories, color=colors, alpha=0.8, edgecolor='black', linewidth=1.2)
        
        ax.set_xlabel('Algorithm', fontsize=12, fontweight='bold')
        ax.set_ylabel('Practical Average Memory (KB)', fontsize=12, fontweight='bold')
        ax.set_title('Theoretical vs Practical: Memory Usage', fontsize=14, fontweight='bold', pad=15)
        ax.set_xticks(x)
        ax.set_xticklabels(algorithms, rotation=45, ha='right', fontsize=10)
        ax.grid(True, alpha=0.3, axis='y', linestyle='--')
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.2f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        fig.tight_layout()
        canvas = FigureCanvas(fig)
        canvas.setMinimumHeight(500)
        print(f"DEBUG: Adding canvas to layout, layout count before: {layout.count()}")
        layout.addWidget(canvas)
        print(f"DEBUG: Canvas added, layout count after: {layout.count()}")
        # Force update
        canvas.draw()
        layout.update()
        
        # İkinci grafikten sonra scroll area'yı aşağı kaydır
        if layout.count() >= 2:
            # Scroll area'yı bul ve ikinci grafiğe kaydır
            scroll_area = None
            parent = layout.parent()
            while parent:
                if isinstance(parent, QScrollArea):
                    scroll_area = parent
                    break
                parent = parent.parent()
            
            if scroll_area:
                # Scroll area'yı en alta kaydır
                scroll_area.verticalScrollBar().setValue(scroll_area.verticalScrollBar().maximum())
    
    def _generate_visualizations(self):
        """Generate visualizations from current results (legacy method, kept for compatibility)."""
        if not self.current_results:
            QMessageBox.warning(self, "Warning", "No results available. Please run tests first.")
            return
        
        self._update_visualizations(self.current_results)
        QMessageBox.information(
            self, 
            "Success", 
            "Visualizations updated successfully!"
        )
        self.statusBar().showMessage("Visualizations updated successfully!")
    
    def run(self):
        """Start the GUI application."""
        self.show()
