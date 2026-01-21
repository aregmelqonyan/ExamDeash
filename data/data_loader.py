# data/dataloader.py
import pandas as pd
import numpy as np

class DataLoader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None
        
    def load_data(self):
        self.data = pd.read_csv(self.file_path, encoding='utf-8-sig')
        return self.data
    
    def get_numeric_columns(self):
        if self.data is None:
            self.load_data()
        numeric_cols = self.data.select_dtypes(include=[np.number]).columns.tolist()
        return numeric_cols
    
    def get_categorical_columns(self):
        if self.data is None:
            self.load_data()
        categorical_cols = self.data.select_dtypes(exclude=[np.number]).columns.tolist()
        return categorical_cols
    
    def get_column_values(self, column_name):
        if self.data is None:
            self.load_data()
        if column_name in self.data.columns:
            return self.data[column_name].dropna().unique().tolist()
        return []
    
    def get_filtered_data(self, filters=None):
        if self.data is None:
            self.load_data()
        
        if filters is None:
            return self.data
        
        filtered_data = self.data.copy()
        for column, value in filters.items():
            if column in filtered_data.columns and value != 'All':
                if column == 'Year':
                    filtered_data = filtered_data[(filtered_data[column] >= value[0]) & (filtered_data[column] <= value[1])]
                elif column == 'Price':
                    filtered_data = filtered_data[(filtered_data[column] >= value[0]) & (filtered_data[column] <= value[1])]
                elif column == 'Mileage':
                    filtered_data = filtered_data[(filtered_data[column] >= value[0]) & (filtered_data[column] <= value[1])]
                else:
                    filtered_data = filtered_data[filtered_data[column] == value]
        
        return filtered_data
    
    def get_summary_stats(self, df=None):
        if df is None:
            if self.data is None:
                self.load_data()
            return self.data.describe()
        return df.describe()