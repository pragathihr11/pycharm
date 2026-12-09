import plotly.express as px
import pandas as pd
df=pd.read_csv("p6a.csv")
df["Date"]=pd.to_datetime(df["Date"])
fig=px.line(df,x="Date",y="Visitors",
            title="WEBSITE TRAFFIC ANALYSIS",
            labels={"Date":"Date","Visitors":"Number of Visitors"},
            hover_data="Visitors")
fig.update_traces(mode="lines+markers",line=dict(color="blue",width=2),
                 marker=dict(color="red",size=8))
fig.update_xaxes(tickangle=45)
fig.show()