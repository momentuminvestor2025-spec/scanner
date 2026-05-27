import plotly.express as px
import plotly.graph_objects as go

def rs_bar(df):
    return px.bar(df.head(15), x='symbol', y='rs_max', color='sector', title='Relative Strength Leaders')

def sector_strength(df):
    agg = df.groupby('sector', as_index=False)['rs_max'].mean().sort_values('rs_max', ascending=False).head(12)
    return px.bar(agg, x='sector', y='rs_max', color='rs_max', title='Sector Strength')

def price_line(hist, symbol):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=hist['date'], y=hist['close'], mode='lines', name=symbol))
    fig.update_layout(title=f'{symbol} Price History', template='plotly_dark')
    return fig
