"""
Report Generator Module

Generates PDF reports from test results.
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from typing import List, Dict
import os
from datetime import datetime

from .data_analyzer import DataAnalyzer
from .visualizer import Visualizer


class ReportGenerator:
    """Generates PDF reports from test results."""
    
    def __init__(self, results: List[Dict] = None):
        """
        Initialize report generator.
        
        Args:
            results: List of test result dictionaries
        """
        self.results = results or []
        self.analyzer = DataAnalyzer(results)
        self.visualizer = Visualizer(results)
        self.output_dir = 'reports'
        os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_report(self, filename: str = None):
        """
        Generate comprehensive PDF report.
        
        Args:
            filename: Output filename (optional)
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(self.output_dir, f"report_{timestamp}.pdf")
        
        # Create PDF document
        doc = SimpleDocTemplate(filename, pagesize=A4)
        story = []
        
        # Get styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30,
            alignment=TA_CENTER
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=12,
            spaceBefore=12
        )
        
        # Title
        story.append(Paragraph("Sorting Algorithms Performance Analysis", title_style))
        story.append(Spacer(1, 0.2*inch))
        story.append(Paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", 
                               styles['Normal']))
        story.append(Spacer(1, 0.3*inch))
        
        # Table of Contents
        story.append(Paragraph("Table of Contents", heading_style))
        toc_items = [
            "1. Executive Summary",
            "2. Methodology",
            "3. Algorithms Overview",
            "4. Experimental Results",
            "5. Performance Analysis",
            "6. Memory Analysis",
            "7. Comparative Analysis",
            "8. Findings and Discussion",
            "9. Conclusion"
        ]
        for item in toc_items:
            story.append(Paragraph(item, styles['Normal']))
        story.append(PageBreak())
        
        # Executive Summary
        story.append(Paragraph("1. Executive Summary", heading_style))
        story.append(Paragraph(
            "This report presents a comprehensive performance analysis of five sorting algorithms: "
            "Quick Sort, Heap Sort, Shell Sort, Merge Sort, and Radix Sort. The analysis includes "
            "time complexity measurements, memory usage analysis, and performance comparisons across "
            "different data characteristics and sizes.",
            styles['Normal']
        ))
        story.append(Spacer(1, 0.2*inch))
        
        # Methodology
        story.append(Paragraph("2. Methodology", heading_style))
        story.append(Paragraph(
            "<b>Test Data:</b> Three types of datasets were used: randomly ordered, partially sorted, "
            "and reverse sorted data.",
            styles['Normal']
        ))
        story.append(Paragraph(
            "<b>Data Sizes:</b> Tests were conducted with small (1,000), medium (10,000), "
            "and large (100,000) datasets.",
            styles['Normal']
        ))
        story.append(Paragraph(
            "<b>Metrics:</b> Execution time (seconds) and memory usage (MB) were measured for each algorithm.",
            styles['Normal']
        ))
        story.append(Spacer(1, 0.2*inch))
        
        # Algorithms Overview
        story.append(Paragraph("3. Algorithms Overview", heading_style))
        
        algorithms_info = [
            ['Algorithm', 'Best Time', 'Avg Time', 'Worst Time', 'Space', 'In-Place'],
            ['Quick Sort', 'O(n log n)', 'O(n log n)', 'O(n²)', 'O(log n)', 'Yes'],
            ['Heap Sort', 'O(n log n)', 'O(n log n)', 'O(n log n)', 'O(1)', 'Yes'],
            ['Shell Sort', 'O(n log n)', 'O(n^1.5)', 'O(n²)', 'O(1)', 'Yes'],
            ['Merge Sort', 'O(n log n)', 'O(n log n)', 'O(n log n)', 'O(n)', 'No'],
            ['Radix Sort', 'O(d*n)', 'O(d*n)', 'O(d*n)', 'O(n+k)', 'No']
        ]
        
        algo_table = Table(algorithms_info)
        algo_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(algo_table)
        story.append(Spacer(1, 0.3*inch))
        
        # Experimental Results
        story.append(Paragraph("4. Experimental Results", heading_style))
        
        if self.results:
            # Create summary table
            comparison = self.analyzer.compare_algorithms()
            
            results_data = [['Algorithm', 'Avg Time (s)', 'Avg Memory (MB)', 'Tests']]
            for algo, stats in comparison.items():
                results_data.append([
                    algo.replace('_', ' ').title(),
                    f"{stats.get('avg_time', 0):.6f}",
                    f"{stats.get('avg_memory', 0):.2f}",
                    str(stats.get('total_tests', 0))
                ])
            
            results_table = Table(results_data)
            results_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(results_table)
            story.append(Spacer(1, 0.3*inch))
        
        # Performance Analysis
        story.append(Paragraph("5. Performance Analysis", heading_style))
        story.append(Paragraph(
            "Performance analysis shows how each algorithm performs across different data types and sizes. "
            "Time complexity measurements reveal practical differences from theoretical expectations.",
            styles['Normal']
        ))
        story.append(Spacer(1, 0.2*inch))
        
        # Memory Analysis
        story.append(Paragraph("6. Memory Analysis", heading_style))
        story.append(Paragraph(
            "Memory usage analysis compares in-place algorithms (Quick Sort, Heap Sort, Shell Sort) "
            "with algorithms requiring additional memory (Merge Sort, Radix Sort).",
            styles['Normal']
        ))
        story.append(Spacer(1, 0.2*inch))
        
        # Findings and Discussion
        story.append(Paragraph("8. Findings and Discussion", heading_style))
        story.append(Paragraph(
            "Key findings from the analysis include:",
            styles['Normal']
        ))
        
        findings = [
            "• Quick Sort performs well on average but can degrade on reverse-sorted data",
            "• Heap Sort provides consistent O(n log n) performance regardless of input",
            "• Shell Sort offers a good balance between simplicity and performance",
            "• Merge Sort provides stable, predictable performance at the cost of memory",
            "• Radix Sort excels with integer data but has limited applicability"
        ]
        
        for finding in findings:
            story.append(Paragraph(finding, styles['Normal']))
        
        story.append(Spacer(1, 0.2*inch))
        
        # Conclusion
        story.append(Paragraph("9. Conclusion", heading_style))
        story.append(Paragraph(
            "The analysis demonstrates that algorithm choice should be based on specific requirements: "
            "data characteristics, memory constraints, and performance priorities. Each algorithm has "
            "its strengths and is optimal for different scenarios.",
            styles['Normal']
        ))
        
        # Build PDF
        doc.build(story)
        print(f"Report generated: {filename}")
        return filename

