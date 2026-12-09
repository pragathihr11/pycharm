
import dash
from dash import dcc,html
from dash.dependencies import Input,Output
import pandas as pd
import plotly.express as px

df=pd.read_csv("Retail_Sales_New_300 (2).csv")

app=dash.Dash(__name__)

category_options=[
    {'label':category,'value':category}
    for category in df['Product Category'].unique()
]

app.layout=html.Div([
    html.H1("Interactive Retail Sales Dashboard"),

    html.Label("Select Product Category"),
    dcc.Dropdown(
        id='category-dropdown',
        options=category_options,
        value=df['Product Category'].iloc[0],
        clearable=False
    ),

    html.Label("Select Quantity Sold"),
    dcc.Slider(
        id='quantity-slider',
        min=df['Quantity Sold'].min(),
        max=df['Quantity Sold'].max(),
        step=1,
        value=df['Quantity Sold'].max()
    ),

    dcc.Graph(id='line-plot'),
    dcc.Graph(id='bar-chart')
])

@app.callback(
    [Output('line-plot','figure'),
     Output('bar-chart','figure')],
    [Input('category-dropdown','value'),
     Input('quantity-slider','value')]
)

def update_visualizations(selected_category,selected_quantity):

    filtered_df=df[df['Product Category']==selected_category]

    day_df=filtered_df[filtered_df['Quantity Sold']<=selected_quantity]

    line_fig=px.line(
        filtered_df,
        x='Order Date',
        y='Sales Amount',
        color='Product Name',
        title="Retail Sales Trend"
    )

    bar_fig=px.bar(
        day_df,
        x='Product Name',
        y='Sales Amount',
        color='Product Name',
        title="Product-wise Sales"
    )

    return line_fig,bar_fig

if __name__ =='__main__':
    app.run(debug=True)
