# data_analyzer.py
import matplotlib.pyplot as plt
import pandas as pd

class DataAnalyzer:
    """
    Handles data visualization and analysis of expense data.
    """
    
    def __init__(self):
        plt.style.use('seaborn-v0_8')  # Modern plot style

    def plot_category_pie_chart(self, expense_manager, month=None):
        """Generate a pie chart of expenses by category"""
        df = expense_manager.get_expenses_for_analysis()
        if df is None or df.empty:
            print("No data available for visualization.")
            return

        # Filter by month if specified
        if month:
            df = df[df['date'].str.startswith(month)]
            if df.empty:
                print(f"No expenses found for {month}")
                return

        # Group by category and sum amounts
        category_totals = df.groupby('category')['amount'].sum()
        
        # Create pie chart
        plt.figure(figsize=(10, 8))
        colors = plt.cm.Set3(range(len(category_totals)))
        
        wedges, texts, autotexts = plt.pie(
            category_totals.values, 
            labels=category_totals.index,
            autopct='%1.1f%%',
            colors=colors,
            startangle=90,
            shadow=True
        )
        
        # Enhance text appearance
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        plt.title(f'Expense Distribution by Category\n({month if month else "All Time"})', fontsize=14, fontweight='bold')
        plt.axis('equal')  # Equal aspect ratio ensures pie is circular
        plt.tight_layout()
        plt.show()

    def plot_monthly_trend(self, expense_manager):
        """Generate a bar chart of monthly expenses"""
        df = expense_manager.get_expenses_for_analysis()
        if df is None or df.empty:
            print("No data available for visualization.")
            return

        # Extract year-month and group
        df['year_month'] = df['date'].str[:7]
        monthly_totals = df.groupby('year_month')['amount'].sum().sort_index()
        
        # Create bar chart
        plt.figure(figsize=(12, 6))
        bars = plt.bar(monthly_totals.index, monthly_totals.values, color='skyblue', edgecolor='navy', alpha=0.7)
        
        # Add value labels on bars
        for bar, value in zip(bars, monthly_totals.values):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(monthly_totals.values)*0.01, 
                    f'${value:.0f}', ha='center', va='bottom', fontweight='bold')
        
        plt.title('Monthly Expense Trend', fontsize=14, fontweight='bold')
        plt.xlabel('Month')
        plt.ylabel('Amount ($)')
        plt.xticks(rotation=45)
        plt.grid(axis='y', alpha=0.3)
        plt.tight_layout()
        plt.show()

    def plot_category_comparison(self, expense_manager, month1, month2):
        """Compare expense categories between two months"""
        df = expense_manager.get_expenses_for_analysis()
        if df is None or df.empty:
            print("No data available for visualization.")
            return

        # Filter data for both months
        df['year_month'] = df['date'].str[:7]
        df1 = df[df['year_month'] == month1]
        df2 = df[df['year_month'] == month2]
        
        if df1.empty or df2.empty:
            print("Not enough data for comparison.")
            return

        # Get category totals for both months
        cat1 = df1.groupby('category')['amount'].sum()
        cat2 = df2.groupby('category')['amount'].sum()
        
        # Get all unique categories
        all_categories = set(cat1.index) | set(cat2.index)
        
        # Prepare data for plotting
        amounts1 = [cat1.get(cat, 0) for cat in all_categories]
        amounts2 = [cat2.get(cat, 0) for cat in all_categories]
        
        # Create comparison chart
        x = range(len(all_categories))
        width = 0.35
        
        plt.figure(figsize=(12, 6))
        plt.bar([i - width/2 for i in x], amounts1, width, label=month1, alpha=0.7)
        plt.bar([i + width/2 for i in x], amounts2, width, label=month2, alpha=0.7)
        
        plt.xlabel('Categories')
        plt.ylabel('Amount ($)')
        plt.title(f'Expense Comparison: {month1} vs {month2}')
        plt.xticks(x, all_categories, rotation=45)
        plt.legend()
        plt.tight_layout()
        plt.show()