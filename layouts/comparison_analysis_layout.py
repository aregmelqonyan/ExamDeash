# layouts/comparison_analysis_layout.py
from dash import dcc, html

def create_comparison_analysis_layout():
    return html.Div([
        html.Div([
            html.H3("Comparison Analysis", className="graph-title"),
            html.P("Compare different car attributes and relationships", className="graph-description")
        ], className="graph-header"),
        
        html.Div([
            html.Div([
                dcc.Graph(id='make-comparison-chart', className="graph-item")
            ], className="graph-card"),
            
            html.Div([
                dcc.Graph(id='engine-body-comparison', className="graph-item")
            ], className="graph-card"),
        ], className="graph-row"),
        
        html.Div([
            html.Div([
                dcc.Graph(id='year-make-heatmap', className="graph-item")
            ], className="graph-card"),
            
            html.Div([
                dcc.Graph(id='price-correlation-chart', className="graph-item")
            ], className="graph-card"),
        ], className="graph-row")
    ], className="graph-container")