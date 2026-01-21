# app.py (updated)
import dash
from dash import html
import dash_bootstrap_components as dbc
from layouts.filters_layout import create_filters_layout
from layouts.price_analysis_layout import create_price_analysis_layout
from layouts.market_insights_layout import create_market_insights_layout
from layouts.data_summary_layout import create_data_summary_layout
from layouts.comparison_analysis_layout import create_comparison_analysis_layout
from callbacks.price_analysis_callbacks import register_price_callbacks
from callbacks.market_insights_callbacks import register_market_insights_callbacks
from callbacks.data_summary_callbacks import register_data_summary_callbacks
from callbacks.comparison_analysis_callbacks import register_comparison_callbacks

app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True,
    meta_tags=[
        {"name": "viewport", "content": "width=device-width, initial-scale=1"}
    ]
)

app.title = "Car Market Analysis Dashboard"

server = app.server

app.layout = html.Div([
    create_filters_layout(),
    create_price_analysis_layout(),
    create_market_insights_layout(),
    create_data_summary_layout(),
    create_comparison_analysis_layout()
])

register_price_callbacks(app)
register_market_insights_callbacks(app)
register_data_summary_callbacks(app)
register_comparison_callbacks(app)

if __name__ == '__main__':
    app.run(debug=True, port=8050)