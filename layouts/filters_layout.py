from dash import dcc, html
from data import data_loader

data_loader = data_loader.DataLoader('data/output.csv')
df = data_loader.load_data()

def create_filters_layout():
    return html.Div([
        html.Link(
            rel="stylesheet",
            href="/assets/css/filters_layout.css"
        ),
        html.Div([
            html.H1("Car Market Analysis Dashboard", className="header-title"),
            html.P("Explore car prices and specifications", className="header-description")
        ], className="header"),
        
        html.Div([
            html.Div([
                html.Label("Select Make", className="filter-label"),
                dcc.Dropdown(
                    id='make-filter',
                    options=[{'label': 'All', 'value': 'All'}] + 
                           [{'label': make, 'value': make} for make in sorted(df['Make'].unique())],
                    value='All',
                    clearable=False,
                    className="filter-dropdown"
                )
            ], className="filter-item"),
            
            html.Div([
                html.Label("Select Engine Type", className="filter-label"),
                dcc.Dropdown(
                    id='engine-filter',
                    options=[{'label': 'All', 'value': 'All'}] + 
                           [{'label': engine, 'value': engine} for engine in sorted(df['Engine'].unique())],
                    value='All',
                    clearable=False,
                    className="filter-dropdown"
                )
            ], className="filter-item"),
            
            html.Div([
                html.Label("Select Body Style", className="filter-label"),
                dcc.Dropdown(
                    id='body-filter',
                    options=[{'label': 'All', 'value': 'All'}] + 
                           [{'label': body, 'value': body} for body in sorted(df['Body style'].unique())],
                    value='All',
                    clearable=False,
                    className="filter-dropdown"
                )
            ], className="filter-item"),
            
            html.Div([
                html.Label("Select Color", className="filter-label"),
                dcc.Dropdown(
                    id='color-filter',
                    options=[{'label': 'All', 'value': 'All'}] + 
                           [{'label': color, 'value': color} for color in sorted(df['Color'].unique())],
                    value='All',
                    clearable=False,
                    className="filter-dropdown"
                )
            ], className="filter-item"),
            
            html.Div([
                html.Label("Select Gearbox", className="filter-label"),
                dcc.RadioItems(
                    id='gearbox-filter',
                    options=[
                        {'label': 'All', 'value': 'All'},
                        {'label': 'Automatic', 'value': 0},
                        {'label': 'Manual', 'value': 1}
                    ],
                    value='All',
                    className="radio-filter"
                )
            ], className="filter-item"),
            
            html.Div([
                html.Label("Custom Cleared", className="filter-label"),
                dcc.RadioItems(
                    id='custom-filter',
                    options=[
                        {'label': 'All', 'value': 'All'},
                        {'label': 'Yes', 'value': 1},
                        {'label': 'No', 'value': 0}
                    ],
                    value='All',
                    className="radio-filter"
                )
            ], className="filter-item"),
            
            html.Div([
                html.Label("Select Year Range", className="filter-label"),
                dcc.RangeSlider(
                    id='year-slider',
                    min=int(df['Year'].min()),
                    max=int(df['Year'].max()),
                    step=1,
                    value=[int(df['Year'].min()), int(df['Year'].max())],
                    marks={str(year): str(year) for year in range(int(df['Year'].min()), int(df['Year'].max())+1, 5)},
                    className="year-slider"
                )
            ], className="filter-item"),
            
            
            html.Div([
    html.Div([
        html.Label("Mileage Range (km)", className="filter-label"),
        dcc.RangeSlider(
            id='mileage-slider',
            min=0,
            max=int(df['Mileage'].max()),
            step=10000,
            value=[0, int(df['Mileage'].max())],
            marks={
                0: '0',
                int(df['Mileage'].max()/2): f'{int(df["Mileage"].max()/2):,}',
                int(df['Mileage'].max()): f'{int(df["Mileage"].max()):,}'
            },
            className="mileage-slider"
        )
    ], className="range-item"),

    html.Div([
        html.Label("Price Range ($)", className="filter-label"),
        dcc.RangeSlider(
            id='price-slider',
            min=int(df['Price'].min()),
            max=int(df['Price'].max()),
            step=1000,
            value=[int(df['Price'].min()), int(df['Price'].max())],
            marks={
                0: '0',
                int(df['Price'].max()/2): f'{int(df["Price"].max()/2):,}',
                int(df['Price'].max()): f'{int(df["Price"].max()):,}'
            },
            className="price-slider"
        )
    ], className="range-item"),
], className="range-container"),

            
            html.Div([
                
            ], className="button-container")
        ], className="filters-container")
    ], className="main-container")