# callbacks/data_summary_callbacks.py
from dash.dependencies import Input, Output
import plotly.graph_objects as go
from data import data_loader
import numpy as np

data_loader = data_loader.DataLoader('data/output.csv')

def register_data_summary_callbacks(app):
    @app.callback(
        Output('key-metrics-cards', 'figure'),
        Output('detailed-summary-chart', 'figure'),
        Output('data-distribution-chart', 'figure'),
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
    def update_data_summary_charts(make, year_range, engine, body, gearbox, color, price_range, mileage_range, custom):
        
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
        
        fig1 = create_key_metrics_cards(df)
        fig2 = create_detailed_summary_chart(df)
        fig3 = create_data_distribution_chart(df)
        
        return fig1, fig2, fig3

def create_key_metrics_cards(df):
    if df.empty:
        return go.Figure()
    
    total_cars = len(df)
    avg_price = df['Price'].mean()
    avg_mileage = df['Mileage'].mean()
    avg_year = df['Year'].mean()
    unique_makes = df['Make'].nunique()
    unique_models = df['Model'].nunique()
    
    fig = go.Figure()
    
    metrics = [
        {"label": "Total Cars", "value": f"{total_cars:,}", "color": "#3b82f6"},
        {"label": "Avg Price", "value": f"${avg_price:,.0f}", "color": "#10b981"},
        {"label": "Avg Mileage", "value": f"{avg_mileage:,.0f} km", "color": "#f59e0b"},
        {"label": "Avg Year", "value": f"{avg_year:.0f}", "color": "#ef4444"},
        {"label": "Unique Makes", "value": f"{unique_makes}", "color": "#8b5cf6"},
        {"label": "Unique Models", "value": f"{unique_models}", "color": "#ec4899"}
    ]
    
    for i, metric in enumerate(metrics):
        fig.add_trace(go.Indicator(
            mode="number",
            title={"text": f"<b>{metric['label']}</b><br>{metric['value']}", "font": {"size": 14}},
            number={"font": {"size": 28, "color": metric['color']}},
            domain={"row": i // 3, "column": i % 3}
        ))
    
    fig.update_layout(
        grid={"rows": 2, "columns": 3, "pattern": "independent"},
        template={"data": {"indicator": [{
            "mode": "number",
            "number": {"font": {"size": 28}},
        }]}},
        height=300,
        margin=dict(t=20, b=20, l=20, r=20),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def create_detailed_summary_chart(df):
    if df.empty:
        return go.Figure()
    
    fig = go.Figure()
    
    categories = ['Price', 'Year', 'Mileage']
    values = [df['Price'].mean(), df['Year'].mean(), df['Mileage'].mean()]
    min_values = [df['Price'].min(), df['Year'].min(), df['Mileage'].min()]
    max_values = [df['Price'].max(), df['Year'].max(), df['Mileage'].max()]
    
    colors = ['#3b82f6', '#10b981', '#f59e0b']
    
    for i in range(len(categories)):
        fig.add_trace(go.Bar(
            x=[categories[i]],
            y=[values[i]],
            name=categories[i],
            marker_color=colors[i],
            text=[f"{values[i]:,.0f}"],
            textposition='auto',
            hovertemplate=f"<b>{categories[i]}</b><br>" +
                         f"Average: {values[i]:,.0f}<br>" +
                         f"Min: {min_values[i]:,.0f}<br>" +
                         f"Max: {max_values[i]:,.0f}<br>" +
                         f"Std Dev: {df[categories[i]].std():,.0f}<extra></extra>"
        ))
    
    fig.update_layout(
        title="Average Values by Category",
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='x unified',
        xaxis_title="Category",
        yaxis_title="Average Value",
        font=dict(size=12),
        margin=dict(t=40, b=40, l=40, r=40),
        showlegend=False
    )
    
    return fig

def create_data_distribution_chart(df):
    if df.empty:
        return go.Figure()
    
    fig = go.Figure()
    
    price_bins = np.linspace(df['Price'].min(), df['Price'].max(), 20)
    year_bins = np.linspace(df['Year'].min(), df['Year'].max(), 10)
    mileage_bins = np.linspace(df['Mileage'].min(), df['Mileage'].max(), 15)
    
    price_counts, _ = np.histogram(df['Price'], bins=price_bins)
    year_counts, _ = np.histogram(df['Year'], bins=year_bins)
    mileage_counts, _ = np.histogram(df['Mileage'], bins=mileage_bins)
    
    fig.add_trace(go.Scatter(
        x=(price_bins[:-1] + price_bins[1:]) / 2,
        y=price_counts,
        mode='lines+markers',
        name='Price',
        line=dict(color='#3b82f6', width=3),
        marker=dict(size=6, color='#3b82f6')
    ))
    
    fig.add_trace(go.Scatter(
        x=(year_bins[:-1] + year_bins[1:]) / 2,
        y=year_counts,
        mode='lines+markers',
        name='Year',
        line=dict(color='#10b981', width=3),
        marker=dict(size=6, color='#10b981')
    ))
    
    fig.add_trace(go.Scatter(
        x=(mileage_bins[:-1] + mileage_bins[1:]) / 2,
        y=mileage_counts,
        mode='lines+markers',
        name='Mileage',
        line=dict(color='#f59e0b', width=3),
        marker=dict(size=6, color='#f59e0b')
    ))
    
    fig.update_layout(
        title="Data Distribution Across Key Metrics",
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='x unified',
        xaxis_title="Value",
        yaxis_title="Frequency",
        font=dict(size=12),
        margin=dict(t=40, b=40, l=40, r=40),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig