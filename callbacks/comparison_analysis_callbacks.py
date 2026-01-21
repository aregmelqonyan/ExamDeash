# callbacks/comparison_analysis_callbacks.py
from dash.dependencies import Input, Output
import plotly.express as px
import plotly.graph_objects as go
from data import data_loader
import pandas as pd

data_loader = data_loader.DataLoader('data/output.csv')

def register_comparison_callbacks(app):
    @app.callback(
        Output('make-comparison-chart', 'figure'),
        Output('engine-body-comparison', 'figure'),
        Output('year-make-heatmap', 'figure'),
        Output('price-correlation-chart', 'figure'),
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
    def update_comparison_charts(make, year_range, engine, body, gearbox, color, price_range, mileage_range, custom):
        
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
        
        fig1 = create_make_comparison_chart(df)
        fig2 = create_engine_body_comparison(df)
        fig3 = create_year_make_heatmap(df)
        fig4 = create_price_correlation_chart(df)
        
        return fig1, fig2, fig3, fig4

def create_make_comparison_chart(df):
    if df.empty:
        return go.Figure()
    
    top_makes = df['Make'].value_counts().head(8).index.tolist()
    df_top = df[df['Make'].isin(top_makes)]
    
    fig = px.box(
        df_top,
        x='Make',
        y='Price',
        color='Make',
        title="Price Distribution by Make (Top 8)",
        points=False
    )
    
    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='x unified',
        xaxis_title="Car Make",
        yaxis_title="Price ($)",
        font=dict(size=12),
        margin=dict(t=40, b=40, l=40, r=40),
        showlegend=False,
        xaxis={'tickangle': 45}
    )
    
    return fig

def create_engine_body_comparison(df):
    if df.empty:
        return go.Figure()
    
    engine_body_data = df.groupby(['Engine', 'Body style']).agg({
        'Price': 'mean',
        'Make': 'count'
    }).reset_index()
    engine_body_data.columns = ['Engine', 'Body style', 'Average Price', 'Count']
    
    fig = px.scatter(
        engine_body_data,
        x='Body style',
        y='Average Price',
        size='Count',
        color='Engine',
        title="Engine vs Body Style Analysis",
        hover_data=['Count']
    )
    
    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='closest',
        xaxis_title="Body Style",
        yaxis_title="Average Price ($)",
        font=dict(size=12),
        margin=dict(t=40, b=40, l=40, r=40),
        xaxis={'tickangle': 45}
    )
    
    return fig

def create_year_make_heatmap(df):
    if df.empty:
        return go.Figure()
    
    top_makes = df['Make'].value_counts().head(10).index.tolist()
    df_top = df[df['Make'].isin(top_makes)]
    
    heatmap_data = pd.crosstab(
        df_top['Make'],
        df_top['Year'].astype(int),
        values=df_top['Price'],
        aggfunc='mean'
    )
    
    fig = go.Figure(data=go.Heatmap(
        z=heatmap_data.values,
        x=heatmap_data.columns,
        y=heatmap_data.index,
        colorscale='Viridis',
        colorbar=dict(title="Avg Price ($)")
    ))
    
    fig.update_layout(
        title="Average Price Heatmap (Make vs Year)",
        plot_bgcolor='white',
        paper_bgcolor='white',
        xaxis_title="Year",
        yaxis_title="Make",
        font=dict(size=12),
        margin=dict(t=40, b=40, l=40, r=40),
        hovermode=False
    )
    
    return fig

def create_price_correlation_chart(df):
    if df.empty:
        return go.Figure()
    
    df_numeric = df[['Price', 'Year', 'Mileage']].copy()
    
    correlation = df_numeric.corr()
    
    fig = go.Figure(data=go.Heatmap(
        z=correlation.values,
        x=correlation.columns,
        y=correlation.index,
        colorscale='RdBu',
        zmin=-1,
        zmax=1,
        text=correlation.round(2).values,
        texttemplate='%{text}',
        textfont={"size": 12}
    ))
    
    fig.update_layout(
        title="Price Correlation Matrix",
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(size=12),
        margin=dict(t=40, b=40, l=40, r=40),
        xaxis_title="Variable",
        yaxis_title="Variable",
        hovermode=False
    )
    
    return fig