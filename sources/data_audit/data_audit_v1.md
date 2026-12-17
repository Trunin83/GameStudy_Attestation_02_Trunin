# ML GameStudy — Data Quality Audit

Дата формирования: 03.12.2026 12:46


## 01_keys

```text
       table_name  total_rows  unique_apps  null_ids  repeated_ids
            games       84843        84843         0             0
           health       84844        84844         0             0
steam_app_details        2000         2000         0             0
            sales         647          647         0             0
        ccu_daily      189405         2000         0        187405
```


## 02_duplicates

```text
          table_name  duplicate_groups  extra_rows
           ccu_daily                 0         0.0
    steam_app_genres                 0         0.0
steam_app_categories                 0         0.0
```


## 03_period

```text
first_date  last_date  observed_dates  calendar_days  null_dates  null_ccu  negative_ccu  zero_ccu  min_ccu  max_ccu
2026-08-06 2026-11-12              99             99           0         0             0       332        0  1450705
```


## 04_coverage

```text
coverage_group  games_count  avg_coverage_pct
          100%         1316            100.00
      95–<100%          279             98.94
       90–<95%          317             94.79
       75–<90%            8             82.07
       50–<75%           12             61.28
          <50%           68              9.92
```


## 05_missing

```text
           table_name       column_name  total_rows  null_count  empty_count  missing_pct
                games            app_id       84843           0            0         0.00
                games              name       84843           0            0         0.00
                games              slug       84843           0            0         0.00
                games      release_date       84843          87            0         0.10
                games           is_free       84843           0            0         0.00
                games    total_positive       84843           0            0         0.00
                games    total_negative       84843           0            0         0.00
                games       health_tier       84843          27            0         0.03
    steam_app_details            app_id        2000           0            0         0.00
    steam_app_details          api_name        2000           0            0         0.00
    steam_app_details          app_type        2000           0            0         0.00
    steam_app_details            genres        2000           0            0         0.00
    steam_app_details        categories        2000           0            0         0.00
    steam_app_details short_description        2000           0            0         0.00
    steam_app_details        final_name        2000           0            0         0.00
steam_games_analytics            app_id        2000           0            0         0.00
steam_games_analytics        final_name        2000           0            0         0.00
steam_games_analytics          app_type        2000           0            0         0.00
steam_games_analytics          peak_ccu        2000           0            0         0.00
steam_games_analytics    avg_daily_peak        2000           0            0         0.00
steam_games_analytics    min_daily_peak        2000           0            0         0.00
steam_games_analytics     days_observed        2000           0            0         0.00
steam_games_analytics        total_days        2000           0            0         0.00
steam_games_analytics      coverage_pct        2000           0            0         0.00
steam_games_analytics      genres_count        2000           0            0         0.00
steam_games_analytics  categories_count        2000           0            0         0.00
    vw_game_analytics            app_id        2000           0            0         0.00
    vw_game_analytics              name        2000           0            0         0.00
    vw_game_analytics          mean_ccu        2000           0            0         0.00
    vw_game_analytics        median_ccu        2000           0            0         0.00
    vw_game_analytics          peak_ccu        2000           0            0         0.00
    vw_game_analytics     observed_days        2000           0            0         0.00
    vw_game_analytics          app_type        2000           0            0         0.00
    vw_game_analytics            genres        2000           0            0         0.00
    vw_game_analytics        categories        2000           0            0         0.00
    vw_game_analytics short_description        2000           0            0         0.00
```


## 06_matching

```text
              source  base_games  matched_games  unmatched_games  match_pct
           ccu_daily        2000           2000                0     100.00
               games        2000           2000                0     100.00
              health        2000           2000                0     100.00
steam_app_categories        2000           1997                3      99.85
    steam_app_genres        2000           1990               10      99.50
               sales        2000            358             1642      17.90
```


## 07_app_types

```text
app_type  apps_count  share_pct
    game        1999      99.95
     mod           1       0.05
```

