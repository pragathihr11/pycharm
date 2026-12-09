import plotly.express as px
import pandas as pd
import numpy as np
import json
import plotly.io as pio

pio.renderers.default = "browser"

india_states = json.load(open('states_india.geojson.txt', 'r'))

df = pd.read_csv('State_AQI_Dataset.csv')

state_id_map = {}

for feature in india_states['features']:
    feature['id'] = feature['properties']['ID_1']
    state_id_map[feature['properties']['NAME_1']] = feature['id']

print(df)

df['id'] = df['State or Union Territory'].map(state_id_map)

df = df.dropna(subset=['id'])

df['AQI'] = pd.to_numeric(df['AQI'], errors='coerce')

df = df.dropna(subset=['AQI'])

fig = px.choropleth(
    df,
    locations='id',
    geojson=india_states,
    featureidkey='id',
    color='AQI',
    hover_name='State or Union Territory',
    hover_data=['AQI'],
    color_continuous_scale='ylOrRd'
)

fig.update_geos(fitbounds='locations', visible=False)

fig.update_layout(
    title_text='Air Quality Index (AQI) Analysis of India',
    title_x=0.5
)

fig.show(renderer='browser')