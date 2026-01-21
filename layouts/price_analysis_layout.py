from dash import dcc, html

def create_price_analysis_layout():
    return html.Div([
        html.Link(
            rel="stylesheet",
            href="/assets/css/price_analysis_layout.css"
        ),
        html.Div([
            html.H3("Price Analysis", className="graph-title"),
            html.P("Analyze car prices distribution and trends", className="graph-description")
        ], className="graph-header"),
        
        html.Div([
            html.Div([
                dcc.Graph(id='price-distribution-chart', className="graph-item")
            ], className="graph-card"),
            
            html.Div([
                dcc.Graph(id='price-by-year-chart', className="graph-item")
            ], className="graph-card"),
        ], className="graph-row"),
        
        html.Div([
            html.Div([
                dcc.Graph(id='price-by-make-chart', className="graph-item")
            ], className="graph-card"),
            
            html.Div([
                dcc.Graph(id='price-milage-scatter', className="graph-item")
            ], className="graph-card"),
        ], className="graph-row")
    ], className="graph-container")