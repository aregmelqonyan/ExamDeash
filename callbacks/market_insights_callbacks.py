# callbacks/market_insights_callbacks.py
from dash.dependencies import Input, Output
import plotly.express as px
import plotly.graph_objects as go
from data import data_loader

data_loader = data_loader.DataLoader('data/output.csv')

def register_market_insights_callbacks(app):
    @app.callback(
        Output('popular-makes-chart', 'figure'),
        Output('engine-distribution-chart', 'figure'),
        Output('body-style-chart', 'figure'),
        Output('year-price-trend', 'figure'),
        Output('color-distribution-chart', 'figure'),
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
    def update_market_insights_charts(make, year_range, engine, body, gearbox, color, price_range, mileage_range, custom):
        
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
        
        fig1 = create_popular_makes_chart(df)
        fig2 = create_engine_distribution_chart(df)
        fig3 = create_body_style_chart(df)
        fig4 = create_year_price_trend(df)
        fig5 = create_color_distribution_chart(df)
        
        return fig1, fig2, fig3, fig4, fig5

def create_popular_makes_chart(df):
    if df.empty:
        return go.Figure()
    
    make_counts = df['Make'].value_counts().head(15).reset_index()
    make_counts.columns = ['Make', 'Count']
    
    fig = px.bar(
        make_counts,
        x='Count',
        y='Make',
        orientation='h',
        title="Top 15 Popular Car Makes",
        color='Count',
        color_continuous_scale='Viridis'
    )
    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='y',
        yaxis={'categoryorder': 'total ascending'},
        xaxis_title="Number of Cars",
        yaxis_title="",
        font=dict(size=12),
        coloraxis_showscale=False,
        margin=dict(t=40, b=40, l=40, r=40)
    )
    return fig

def create_engine_distribution_chart(df):
    if df.empty:
        return go.Figure()
    
    engine_counts = df['Engine'].value_counts().reset_index()
    engine_counts.columns = ['Engine', 'Count']
    
    fig = px.pie(
        engine_counts,
        values='Count',
        names='Engine',
        title="Engine Type Distribution",
        hole=0.4,
        # color_discrete_sequence=px.colors.sequential.RdBu
    )
    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='closest',
        font=dict(size=12),
        margin=dict(t=40, b=40, l=40, r=40),
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    fig.update_traces(
        textposition='inside',
        textinfo='percent+label',
        insidetextfont=dict(color='white', size=11)
    )
    return fig

def create_body_style_chart(df):
    if df.empty:
        return go.Figure()
    
    body_counts = df['Body style'].value_counts().reset_index()
    body_counts.columns = ['Body Style', 'Count']
    
    fig = px.bar(
        body_counts,
        x='Body Style',
        y='Count',
        title="Body Style Distribution",
        color='Count',
        color_continuous_scale='Blues'
    )
    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='x unified',
        xaxis_title="Body Style",
        yaxis_title="Number of Cars",
        font=dict(size=12),
        coloraxis_showscale=False,
        margin=dict(t=40, b=40, l=40, r=40),
        xaxis={'tickangle': 45}
    )
    fig.update_traces(
        marker_line_width=1,
        marker_line_color='white'
    )
    return fig

def create_year_price_trend(df):
    if df.empty:
        return go.Figure()
    
    yearly_stats = df.groupby('Year').agg({
        'Price': ['mean', 'count']
    }).reset_index()
    yearly_stats.columns = ['Year', 'Average Price', 'Car Count']
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=yearly_stats['Year'],
        y=yearly_stats['Average Price'],
        mode='lines+markers',
        name='Average Price',
        line=dict(color='#10b981', width=3),
        marker=dict(size=8, color='#10b981'),
        yaxis='y'
    ))
    
    fig.add_trace(go.Bar(
        x=yearly_stats['Year'],
        y=yearly_stats['Car Count'],
        name='Number of Cars',
        marker_color='rgba(59, 130, 246, 0.6)',
        yaxis='y2'
    ))
    
    fig.update_layout(
        title="Yearly Price Trend & Car Count",
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='x unified',
        xaxis_title="Year",
        font=dict(size=12),
        margin=dict(t=40, b=40, l=40, r=40),
        yaxis=dict(
            title="Average Price ($)",
            # titlefont=dict(color='#10b981'),
            tickfont=dict(color='#10b981')
        ),
        yaxis2=dict(
            title="Number of Cars",
            # titlefont=dict(color='#3b82f6'),
            tickfont=dict(color='#3b82f6'),
            overlaying='y',
            side='right'
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    return fig

def create_color_distribution_chart(df):
    if df.empty:
        return go.Figure()
    
    color_counts = df['Color'].value_counts().reset_index()
    color_counts.columns = ['Color', 'Count']
    
    fig = px.treemap(
        color_counts,
        path=['Color'],
        values='Count',
        title="Color Distribution",
        
    )
    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(size=12),
        margin=dict(t=40, b=40, l=40, r=40),
        hovermode=False
    )
    fig.update_traces(
        textinfo="label+value+percent parent",
        textfont=dict(size=14, color='white'),
        textposition="middle center",
        hoverinfo='skip',
        hovertemplate=None
    )
    return fig