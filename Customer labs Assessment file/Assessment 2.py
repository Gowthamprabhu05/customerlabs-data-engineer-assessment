# -*- coding: utf-8 -*-
"""
Created on Tue Dec  9 10:11:08 2025

@author: acer
"""


import streamlit as st
import duckdb
import pandas as pd
import time

DB_FILE = "../events.db"  
REFRESH_INTERVAL = 2  

st.set_page_config(page_title="Realtime Attribution (Local)", layout="wide")
st.title("Realtime Attribution — Local (DuckDB)")

@st.cache_data(ttl=5)
def run_query(sql):
    con = duckdb.connect(DB_FILE)
    df = con.execute(sql).df()
    con.close()
    return df

col1, col2, col3 = st.columns([1,2,1])

with col1:
    st.subheader("Filters")
    days = st.selectbox("Lookback (days)", [7,14,30], index=2)
    attribution = st.radio("Attribution", ["First-Click", "Last-Click"])
    refresh = st.checkbox("Auto-refresh live events", value=True)

with col2:
    st.subheader("KPIs")
    if attribution == "First-Click":
        sql_kpi = f"select count(*) as cnt from mart_first_click"
    else:
        sql_kpi = f"select count(*) as cnt from mart_last_click"
    kpi_df = run_query(sql_kpi)
    kpi_val = int(kpi_df['cnt'].iloc[0]) if not kpi_df.empty else 0
    st.metric(label=f"Total conversions ({attribution})", value=kpi_val)

with col3:
    st.subheader("Info")
    st.write("Local DuckDB file: `events.db`")
    st.write("Lookback (dbt models use 30 days by default)")

# Time series (daily counts)
st.markdown("### 14-day conversions (daily)")
if attribution == "First-Click":
    ts_sql = """
    select date(conv_ts) as day, count(*) as cnt
    from mart_first_click
    group by 1
    order by 1 desc
    limit 14
    """
else:
    ts_sql = """
    select date(conv_ts) as day, count(*) as cnt
    from mart_last_click
    group by 1
    order by 1 desc
    limit 14
    """
ts_df = run_query(ts_sql)
if ts_df.empty:
    st.info("No conversions yet. Run the streaming script to generate test conversions.")
else:
    st.line_chart(ts_df.set_index('day')['cnt'])

# Channel breakdown
st.markdown("### Channel breakdown")
if attribution == "First-Click":
    cb_sql = """
    select first_source as channel, count(*) as cnt
    from mart_first_click
    group by 1
    order by 2 desc
    limit 10
    """
else:
    cb_sql = """
    select last_source as channel, count(*) as cnt
    from mart_last_click
    group by 1
    order by 2 desc
    limit 10
    """
cb_df = run_query(cb_sql)
st.bar_chart(cb_df.set_index('channel')['cnt'])


st.markdown("### Live events (last 20)")
live_sql = "select event_id, event_name, event_timestamp, user_pseudo_id, source, medium from raw_events order by event_timestamp desc limit 20"
live_df = run_query(live_sql)
st.dataframe(live_df)

if refresh:
    st.write(f"Auto-refresh every {REFRESH_INTERVAL} seconds.")
    while True:
        time.sleep(REFRESH_INTERVAL)
        st.experimental_rerun()
