from dash import dcc, html

def create_market_insights_layout():
    return html.Div([
        html.Link(
            rel="stylesheet",
            href="/assets/css/market_insights_layout.module.css"
        ),
        html.Div([
            html.H3("Market Insights", className="graph-title"),
            html.P("Detailed analysis of car market trends", className="graph-description")
        ], className="graph-header"),
        
        html.Div([
            html.Div([
                dcc.Graph(id='popular-makes-chart', className="graph-item")
            ], className="graph-card"),
            
            html.Div([
                dcc.Graph(id='engine-distribution-chart', className="graph-item")
            ], className="graph-card"),
        ], className="graph-row"),
        
        html.Div([
            html.Div([
                dcc.Graph(id='body-style-chart', className="graph-item")
            ], className="graph-card"),
            
            html.Div([
                dcc.Graph(id='year-price-trend', className="graph-item")
            ], className="graph-card"),
        ], className="graph-row"),
        
        html.Div([
            html.Div([
                dcc.Graph(id='color-distribution-chart', className="graph-item")
            ], className="graph-card-full"),
        ], className="graph-row")
    ], className="graph-container")