from dash import dcc, html

def create_data_summary_layout():
    return html.Div([

        html.Link(
            rel="stylesheet",
            href="/assets/css/data_summary_layout.module.css"
        ),

        html.Div([
            html.H3("Data Summary", className="graph-title"),
            html.P(
                "Key insights and statistics about the car market",
                className="graph-description"
            )
        ], className="graph-header"),

        html.Div([
            html.Div([
                dcc.Graph(id='key-metrics-cards', className="graph-item-full")
            ], className="graph-card-full"),
        ], className="graph-row"),

        html.Div([
            html.Div([
                dcc.Graph(id='detailed-summary-chart', className="graph-item")
            ], className="graph-card"),

            html.Div([
                dcc.Graph(id='data-distribution-chart', className="graph-item")
            ], className="graph-card"),
        ], className="graph-row")

    ], className="graph-container")
