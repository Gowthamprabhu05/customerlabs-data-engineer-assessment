# -*- coding: utf-8 -*-
"""
Created on Mon Dec  8 15:53:23 2025

@author: acer
"""

from google.cloud import bigquery
import time, uuid, random
from datetime import datetime, timezone

PROJECT = "my_proj"
DATASET = "ga4"
TABLE = "raw_events"
client = bigquery.Client(project=PROJECT)
table_ref = client.dataset(DATASET).table(TABLE)

CHANNELS = [
    {"source":"google","medium":"organic"},
    {"source":"newsletter","medium":"email"},
    {"source":"ads","medium":"cpc"},
    {"source":"referral_site","medium":"referral"},
    {"source":"(direct)","medium":"direct"}
]

def make_event(user=None):
    ts_micros = int(datetime.now(timezone.utc).timestamp()*1_000_000)
    eid = str(uuid.uuid4())
    ch = random.choice(CHANNELS)
    return {
      "insertId": eid,  # recommended id for de-dupe by BigQuery streaming buffer
      "json": {
        "event_id": eid,
        "event_name": random.choices(["page_view","session_start","conversion"], weights=[70,20,10])[0],
        "event_timestamp": ts_micros,
        "user_pseudo_id": user or f"user_{random.randint(1,6)}",
        "traffic_source": {"source": ch["source"], "medium": ch["medium"], "name": None},
        "platform": "web"
      }
    }

def stream(n=10, delay=0.5):
    errors = []
    for i in range(n):
        row = make_event()
        
        response = client.insert_rows_json(table_ref, [row['json']], row_ids=[row['insertId']])
        if response:
            errors.append(response)
        time.sleep(delay)
    if errors:
        print("Errors:", errors)
    else:
        print(f"Inserted {n} rows")

if __name__ == "__main__":
    stream(20, 0.4)
