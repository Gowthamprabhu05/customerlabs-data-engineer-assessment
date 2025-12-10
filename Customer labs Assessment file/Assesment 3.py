# -*- coding: utf-8 -*-
"""
Created on Wed Dec 10 13:43:58 2025

@author: acer
"""

# stream_events_local.py
"""
Local streaming simulator that writes synthetic events into a DuckDB file `events.db`.
Run: python stream_events_local.py
"""

import duckdb
import time
import uuid
import random
from datetime import datetime, timezone

DB_FILE = "events.db"
TABLE = "raw_events"

CHANNELS = [
    {"source":"google","medium":"organic"},
    {"source":"newsletter","medium":"email"},
    {"source":"ads","medium":"cpc"},
    {"source":"referral_site","medium":"referral"},
    {"source":"(direct)","medium":"direct"}
]

def ensure_table(con):
    # Create table if not exists (schema matches sample_data/raw_events.csv)
    con.execute(f"""
    CREATE TABLE IF NOT EXISTS {TABLE} (
        event_id VARCHAR,
        event_name VARCHAR,
        event_timestamp BIGINT,
        user_pseudo_id VARCHAR,
        user_id VARCHAR,
        source VARCHAR,
        medium VARCHAR,
        campaign VARCHAR,
        platform VARCHAR
    )
    """)

def make_event(user=None):
    ts_micros = int(datetime.now(timezone.utc).timestamp()*1_000_000)
    eid = str(uuid.uuid4())
    ch = random.choice(CHANNELS)
    return (
        eid,
        random.choices(["page_view","session_start","conversion"], weights=[70,20,10])[0],
        ts_micros,
        user or f"user_{random.randint(1,6)}",
        None,
        ch["source"],
        ch["medium"],
        None,
        "web"
    )

def stream(n=20, delay=0.4):
    con = duckdb.connect(DB_FILE)
    ensure_table(con)
    for i in range(n):
        row = make_event()
        con.execute(f"INSERT INTO {TABLE} VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", row)
        print(f"Inserted event {i+1}/{n} id={row[0]} ts={row[2]} user={row[3]} src={row[5]}")
        time.sleep(delay)
    con.close()
    print("Streaming complete.")

if __name__ == "__main__":
    stream()
