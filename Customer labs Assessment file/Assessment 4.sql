 models/staging/stg_raw_events.sql
with raw as (
    select
        event_id,
        event_name,
        event_timestamp,
        (event_timestamp / 1000000)::BIGINT as event_ts_seconds,
        event_timestamp::BIGINT as event_ts_micros,
        user_pseudo_id,
        user_id,
        source,
        medium,
        campaign,
        platform
    from raw_events
    where event_timestamp is not null
)

select
    event_id,
    event_name,
    event_timestamp,
    to_timestamp(event_ts_seconds) as event_ts, -- duckdb to_timestamp expects seconds
    user_pseudo_id,
    coalesce(user_id, user_pseudo_id) as user_id_resolved,
    source,
    medium,
    campaign,
    platform
from raw
dbt_project/models/intermediate/int_touches.sql
sql
Copy code
-- models/intermediate/int_touches.sql
-- Touches = events with non-empty source/medium that count as marketing touches
select
  event_id as touch_id,
  user_id_resolved,
  event_ts,
  source,
  medium,
  campaign,
  event_name
from {{ ref('stg_raw_events') }}
where coalesce(source, '') != ''
  and event_name in ('page_view','session_start','screen_view','first_visit')
dbt_project/models/marts/mart_first_click.sql
sql
Copy code
-- models/marts/mart_first_click.sql
-- For each conversion, find earliest touch within lookback window (30 days)

with conversions as (
  select
    event_id as conv_id,
    user_id_resolved,
    event_ts as conv_ts
  from {{ ref('stg_raw_events') }}
  where event_name = 'conversion'
),

touches as (
  select * from {{ ref('int_touches') }}
),

touches_in_window as (
  select
    c.conv_id,
    c.user_id_resolved,
    c.conv_ts,
    t.touch_id,
    t.event_ts as touch_ts,
    t.source,
    t.medium,
    t.campaign,
    row_number() over (partition by c.conv_id order by t.event_ts asc, t.touch_id) as rn_first
  from conversions c
  left join touches t
    on c.user_id_resolved = t.user_id_resolved
    and t.event_ts between date_add('day', -30, c.conv_ts) and c.conv_ts
)

select
  conv_id,
  user_id_resolved,
  conv_ts,
  coalesce(source, '(direct)') as first_source,
  coalesce(medium, '(direct)') as first_medium,
  coalesce(campaign, '') as first_campaign,
  touch_ts
from touches_in_window
where rn_first = 1
dbt_project/models/marts/mart_last_click.sql
sql
Copy code
-- models/marts/mart_last_click.sql
with conversions as (
  select
    event_id as conv_id,
    user_id_resolved,
    event_ts as conv_ts
  from {{ ref('stg_raw_events') }}
  where event_name = 'conversion'
),

touches as (
  select * from {{ ref('int_touches') }}
),

touches_in_window as (
  select
    c.conv_id,
    c.user_id_resolved,
    c.conv_ts,
    t.touch_id,
    t.event_ts as touch_ts,
    t.source,
    t.medium,
    t.campaign,
    row_number() over (partition by c.conv_id order by t.event_ts desc, t.touch_id desc) as rn_last
  from conversions c
  left join touches t
    on c.user_id_resolved = t.user_id_resolved
    and t.event_ts between date_add('day', -30, c.conv_ts) and c.conv_ts
)

select
  conv_id,
  user_id_resolved,
  conv_ts,
  coalesce(source, '(direct)') as last_source,
  coalesce(medium, '(direct)') as last_medium,
  coalesce(campaign, '') as last_campaign,
  touch_ts
from touches_in_window
where rn_last = 1