from dash.dependencies import Input, Output
import plotly.express as px
import plotly.graph_objects as go
from data import data_loader

data_loader = data_loader.DataLoader('data/output.csv')

def register_price_callbacks(app):
    @app.callback(
        Output('price-distribution-chart', 'figure'),
        Output('price-by-year-chart', 'figure'),
        Output('price-by-make-chart', 'figure'),
        Output('price-milage-scatter', 'figure'),
        Input('make-filter', 'value'),
        Input('year-slider', 'value'),
        Input('engine-filter', 'value'),
        Input('body-filter', 'value'),
        Input('gearbox-filter', 'value'),
        Input('color-filter', 'value'),
        Input('price-slider', 'value'),
        Input('mileage-slider', 'value'),
        Input('custom-filter', 'value')
    )
    def update_price_charts(make, year_range, engine, body, gearbox, color, price_range, mileage_range, custom):
        
        filters = {}
        if make != 'All': filters['Make'] = make
        if engine != 'All': filters['Engine'] = engine
        if body != 'All': filters['Body style'] = body
        if gearbox != 'All': filters['Gearbox'] = gearbox
        if color != 'All': filters['Color'] = color
        if custom != 'All': filters['Custom cleared'] = custom
        
        filters['Year'] = year_range
        filters['Price'] = price_range
        filters['Mileage'] = mileage_range
        
        df = data_loader.get_filtered_data(filters)
        
        fig1 = create_price_distribution_chart(df)
        fig2 = create_price_by_year_chart(df)
        fig3 = create_top_makes_chart(df)
        fig4 = create_price_mileage_scatter(df)
        
        return fig1, fig2, fig3, fig4

def create_price_distribution_chart(df):
    if df.empty:
        return go.Figure()
    
    fig = px.histogram(
        df,
        x='Price',
        nbins=30,
        title="Price Distribution",
        color_discrete_sequence=['#3b82f6'],
        opacity=0.8
    )
    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='x unified',
        bargap=0.1,
        xaxis_title="Price ($)",
        yaxis_title="Number of Cars",
        font=dict(size=12),
        margin=dict(t=40, b=40, l=40, r=40)
    )
    fig.update_traces(
        marker_line_width=1,
        marker_line_color='white'
    )
    return fig

def create_price_by_year_chart(df):
    if df.empty:
        return go.Figure()
    
    price_by_year = df.groupby('Year')['Price'].mean().reset_index()
    
    fig = px.line(
        price_by_year,
        x='Year',
        y='Price',
        title="Average Price by Year",
        markers=True,
        line_shape='spline'
    )
    fig.update_traces(
        line=dict(color='#10b981', width=3),
        marker=dict(size=8, color='#10b981')
    )
    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='x unified',
        xaxis_title="Year",
        yaxis_title="Average Price ($)",
        font=dict(size=12),
        margin=dict(t=40, b=40, l=40, r=40)
    )
    return fig

def create_top_makes_chart(df):
    if df.empty:
        return go.Figure()
    
    top_makes = df.groupby('Make')['Price'].mean().nlargest(10).reset_index()
    
    fig = px.bar(
        top_makes,
        x='Price',
        y='Make',
        orientation='h',
        title="Top 10 Makes by Average Price",
        color='Price',
        color_continuous_scale='Blues'
    )
    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        yaxis={'categoryorder': 'total ascending'},
        xaxis_title="Average Price ($)",
        yaxis_title="",
        font=dict(size=12),
        coloraxis_showscale=False,
        margin=dict(t=40, b=40, l=40, r=40),
        hovermode=False
    )
    return fig

def create_price_mileage_scatter(df):
    if df.empty:
        return go.Figure()
    
    fig = px.scatter(
        df,
        x='Mileage',
        y='Price',
        color='Make',
        title="Price vs Mileage",
        opacity=0.7,
        hover_data=['Year', 'Model']
    )
    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='closest',
        xaxis_title="Mileage (km)",
        yaxis_title="Price ($)",
        font=dict(size=12),
        showlegend=False,
        margin=dict(t=40, b=40, l=40, r=40)
    )
    return fig