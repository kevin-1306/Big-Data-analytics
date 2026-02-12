import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px

# Load aggregated data
df = pd.read_csv('aggregated_inventory.csv')
df['date_day'] = pd.to_datetime(df['date_day'])

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Inventory Management Dashboard"),
    
    html.Div([
        html.Label("Select Product:"),
        dcc.Dropdown(
            id='product-dropdown',
            options=[{'label': prod, 'value': prod} for prod in df['product'].unique()],
            value=df['product'].unique().tolist(),
            multi=True
        ),
    ]),
    
    html.Div([
        html.Label("Select Date Range:"),
        dcc.DatePickerRange(
            id='date-picker',
            min_date_allowed=df['date_day'].min(),
            max_date_allowed=df['date_day'].max(),
            start_date=df['date_day'].min(),
            end_date=df['date_day'].max()
        ),
    ]),
    
    dcc.Graph(id='stock-line-chart'),
    dcc.Graph(id='change-bar-chart')
])

@app.callback(
    [Output('stock-line-chart', 'figure'),
     Output('change-bar-chart', 'figure')],
    [Input('product-dropdown', 'value'),
     Input('date-picker', 'start_date'),
     Input('date-picker', 'end_date')]
)
def update_charts(selected_products, start_date, end_date):
    filtered_df = df[df['product'].isin(selected_products)]
    filtered_df = filtered_df[(filtered_df['date_day'] >= start_date) & (filtered_df['date_day'] <= end_date)]
    
    # Line chart: Ending stock over time
    line_fig = px.line(filtered_df, x='date_day', y='ending_stock', color='product', title='Daily Ending Stock Trend')
    
    # Bar chart: Average daily change by product
    avg_changes = filtered_df.groupby('product')['daily_change'].mean().reset_index()
    bar_fig = px.bar(avg_changes, x='product', y='daily_change', title='Average Daily Stock Change')
    
    return line_fig, bar_fig

if __name__ == '__main__':
    app.run(debug=True)