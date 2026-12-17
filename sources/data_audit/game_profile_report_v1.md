# ML GameStudy — Game Profile 1.0

Дата: 03.12.2026 13:40


## 01_validation

```text
                                        0
total_rows                           1999
total_columns                         127
unique_games                         1999
duplicate_app_ids                       0
missing_app_ids                         0
missing_target                          0
negative_target                         0
invalid_coverage                        0
invalid_eligible_coverage               0
negative_game_age                       0
games_with_pre_release_observations    11
domain_review_candidates                8
ml_sample_size                       1911
strict_sample_size                   1315
binary_features_count                  85
```


## 02_domain_review

```text
 app_id            final_name app_type                                                                               genres
 365670               Blender     game                        Video Production, Design & Illustration, Animation & Modeling
1366800           Crosshair X     game                               Indie, Action, Adventure, Utilities, Software Training
1905180            OBS Studio     game                                                          Video Production, Utilities
1009850 OVR Advanced Settings     game                                                                            Utilities
 629520              Soundpad     game                                                          Audio Production, Utilities
1325860          VTube Studio     game                                        Video Production, Animation & Modeling, Indie
 431960      Wallpaper Engine     game Photo Editing, Design & Illustration, Animation & Modeling, Indie, Utilities, Casual
3003300        ZM Desktop Elf     game                                                      Utilities, Free To Play, Casual
1281930            tModLoader      mod                                          Free To Play, Action, Adventure, RPG, Indie
```


## 03_profile_schema

```text
           column_name      data_type  null_count  missing_pct
                app_id          int64           0         0.00
             game_name            str           0         0.00
              app_type            str           0         0.00
          release_date datetime64[us]           4         0.20
         game_age_days          Int64           4         0.20
               is_free           bool           0         0.00
     short_description            str           0         0.00
          genres_count          int64           0         0.00
           genres_list            str          10         0.50
      categories_count          int64           0         0.00
       categories_list            str           3         0.15
        total_positive          int64           0         0.00
        total_negative          int64           0         0.00
         total_reviews          int64           0         0.00
        positive_ratio        float64           3         0.15
        avg_daily_peak        float64           0         0.00
     median_daily_peak        float64           0         0.00
        max_daily_peak          int64           0         0.00
        min_daily_peak          int64           0         0.00
        std_daily_peak        float64           0         0.00
         cv_daily_peak        float64           0         0.00
           trend_slope        float64          21         1.05
relative_trend_pct_day        float64          21         1.05
         zero_ccu_days          int64           0         0.00
          period_start datetime64[us]           0         0.00
            period_end datetime64[us]           0         0.00
            total_days          int64           0         0.00
     first_observation datetime64[us]           0         0.00
      last_observation datetime64[us]           0         0.00
         days_observed          int64           0         0.00
          coverage_pct        float64           0         0.00
         eligible_days          Int64           4         0.20
      pre_release_days          Int64           4         0.20
           health_tier            str           0         0.00
       current_players        float64        1826        91.35
  missing_release_date           bool           0         0.00
        missing_genres           bool           0         0.00
    missing_categories           bool           0         0.00
   needs_domain_review           bool           0         0.00
 eligible_coverage_pct        float64           4         0.20
        ml_sample_flag           bool           0         0.00
    strict_sample_flag           bool           0         0.00
               genre_1          uint8           0         0.00
              genre_18          uint8           0         0.00
               genre_2          uint8           0         0.00
              genre_23          uint8           0         0.00
              genre_25          uint8           0         0.00
              genre_28          uint8           0         0.00
              genre_29          uint8           0         0.00
               genre_3          uint8           0         0.00
              genre_37          uint8           0         0.00
               genre_4          uint8           0         0.00
              genre_51          uint8           0         0.00
              genre_52          uint8           0         0.00
              genre_53          uint8           0         0.00
              genre_55          uint8           0         0.00
              genre_56          uint8           0         0.00
              genre_57          uint8           0         0.00
              genre_58          uint8           0         0.00
              genre_70          uint8           0         0.00
               genre_9          uint8           0         0.00
            category_1          uint8           0         0.00
            category_2          uint8           0         0.00
            category_8          uint8           0         0.00
            category_9          uint8           0         0.00
           category_13          uint8           0         0.00
           category_14          uint8           0         0.00
           category_15          uint8           0         0.00
           category_16          uint8           0         0.00
           category_17          uint8           0         0.00
           category_18          uint8           0         0.00
           category_20          uint8           0         0.00
           category_22          uint8           0         0.00
           category_23          uint8           0         0.00
           category_24          uint8           0         0.00
           category_25          uint8           0         0.00
           category_27          uint8           0         0.00
           category_28          uint8           0         0.00
           category_29          uint8           0         0.00
           category_30          uint8           0         0.00
           category_31          uint8           0         0.00
           category_32          uint8           0         0.00
           category_35          uint8           0         0.00
           category_36          uint8           0         0.00
           category_37          uint8           0         0.00
           category_38          uint8           0         0.00
           category_39          uint8           0         0.00
           category_40          uint8           0         0.00
           category_41          uint8           0         0.00
           category_42          uint8           0         0.00
           category_43          uint8           0         0.00
           category_44          uint8           0         0.00
           category_47          uint8           0         0.00
           category_48          uint8           0         0.00
           category_49          uint8           0         0.00
           category_51          uint8           0         0.00
           category_52          uint8           0         0.00
           category_53          uint8           0         0.00
           category_54          uint8           0         0.00
           category_55          uint8           0         0.00
           category_56          uint8           0         0.00
           category_57          uint8           0         0.00
           category_58          uint8           0         0.00
           category_59          uint8           0         0.00
           category_60          uint8           0         0.00
           category_61          uint8           0         0.00
           category_62          uint8           0         0.00
           category_63          uint8           0         0.00
           category_64          uint8           0         0.00
           category_65          uint8           0         0.00
           category_66          uint8           0         0.00
           category_67          uint8           0         0.00
           category_68          uint8           0         0.00
           category_69          uint8           0         0.00
           category_70          uint8           0         0.00
           category_71          uint8           0         0.00
           category_72          uint8           0         0.00
           category_73          uint8           0         0.00
           category_74          uint8           0         0.00
           category_75          uint8           0         0.00
           category_76          uint8           0         0.00
           category_77          uint8           0         0.00
           category_78          uint8           0         0.00
           category_79          uint8           0         0.00
           category_80          uint8           0         0.00
           category_81          uint8           0         0.00
           category_82          uint8           0         0.00
```


## 04_descriptive_statistics

```text
                metric   count          mean            std           min          1%         25%         50%          75%           95%           99%             max
        avg_daily_peak  1999.0   5567.590178   42789.972707      3.737374   33.005556  156.887538  334.707071  1109.656566  16939.441414   81731.10404  1238948.454545
     median_daily_peak  1999.0   5318.085043   42426.622082           0.0       22.97       147.0       310.5       1048.5       15604.8      78662.54       1240760.0
        max_daily_peak  1999.0   9201.156578   55517.615404          59.0       89.98       316.0       718.0       2404.5       35073.9     146748.76       1450705.0
        std_daily_peak  1999.0   1366.495572    7064.655592           0.0         0.0   52.229868  119.450677    393.72008   4801.832444  24869.374683   159067.582846
         cv_daily_peak  1999.0     40.300289      35.002658           0.0         0.0   25.893664   32.893066    43.549694     82.736594    189.680734       663.10908
           trend_slope  1978.0    -16.375754    1240.090196 -37443.325275 -646.152829   -1.999173   -0.389415     0.151599      8.684647    132.307121        39011.75
relative_trend_pct_day  1978.0     -0.409178       5.849156    -92.372881   -4.111389   -0.395139   -0.147647      0.06682      0.914755      2.897317      100.689655
          coverage_pct  1999.0     95.656919       16.66682      1.010101    1.010101   98.989899       100.0        100.0         100.0         100.0           100.0
 eligible_coverage_pct  1995.0      96.20009      15.001729      1.010101    4.487013   98.989899       100.0        100.0         100.0         100.0           100.0
         game_age_days  1995.0   2378.459649    1675.994528           2.0        28.0       998.5      2059.0       3409.5        5627.9       7182.54         10220.0
         total_reviews  1999.0  67833.295148  279347.993816           0.0      460.48      5656.0     17126.0      50440.5      251607.4     909740.14       9976321.0
        positive_ratio  1996.0      0.848447       0.109717      0.322223    0.489951    0.796846    0.877015     0.931842      0.970293      0.981521        0.992434
```


## 05_binary_dictionary

```text
feature_name feature_group                         description
     genre_1         genre                              Action
     genre_2         genre                            Strategy
    genre_37         genre                        Free To Play
    genre_25         genre                           Adventure
     genre_9         genre                              Racing
     genre_3         genre                                 RPG
     genre_4         genre                              Casual
    genre_23         genre                               Indie
    genre_28         genre                          Simulation
    genre_29         genre               Massively Multiplayer
    genre_70         genre                        Early Access
    genre_18         genre                              Sports
    genre_51         genre                Animation & Modeling
    genre_53         genre               Design & Illustration
    genre_58         genre                    Video Production
    genre_52         genre                    Audio Production
    genre_57         genre                           Utilities
    genre_56         genre                   Software Training
    genre_55         genre                       Photo Editing
  category_1      category                        Multi-player
  category_9      category                               Co-op
 category_29      category                 Steam Trading Cards
 category_30      category                      Steam Workshop
 category_40      category                SteamVR Collectibles
 category_35      category                    In-App Purchases
 category_67      category                      Camera Comfort
 category_66      category                  Color Alternatives
 category_68      category              Custom Volume Controls
  category_8      category            Valve Anti-Cheat enabled
 category_63      category                      Steam Timeline
 category_49      category                                 PvP
 category_36      category                          Online PvP
 category_37      category             Shared/Split Screen PvP
 category_75      category                Keyboard Only Option
 category_69      category                        Stereo Sound
 category_62      category                      Family Sharing
  category_2      category                       Single-player
 category_78      category               Adjustable Difficulty
 category_74      category        Playable without Timed Input
 category_79      category                        Save Anytime
 category_28      category             Full controller support
 category_55      category        DualShock Controller Support
 category_56      category        DualShock Controller Support
 category_57      category        DualSense Controller Support
 category_58      category        DualSense Controller Support
 category_23      category                         Steam Cloud
 category_41      category                Remote Play on Phone
 category_42      category               Remote Play on Tablet
 category_22      category                  Steam Achievements
 category_13      category                  Captions available
 category_59      category             Steam Input API Support
 category_65      category                    Subtitle Options
 category_70      category                      Surround Sound
 category_16      category                 Includes Source SDK
 category_14      category                Commentary available
 category_44      category                Remote Play Together
 category_27      category          Cross-Platform Multiplayer
 category_15      category                               Stats
 category_17      category               Includes level editor
 category_18      category          Partial Controller Support
 category_25      category                  Steam Leaderboards
 category_43      category                   Remote Play on TV
 category_38      category                        Online Co-op
 category_39      category           Shared/Split Screen Co-op
 category_24      category                 Shared/Split Screen
 category_51      category                      Steam Workshop
 category_47      category                             LAN PvP
 category_48      category                           LAN Co-op
 category_80      category #category_playable_at_your_own_pace
 category_20      category                                 MMO
 category_64      category                Adjustable Text Size
 category_76      category                   Mouse Only Option
 category_60      category                 Gamepad Recommended
 category_53      category                        VR Supported
 category_52      category          Tracked Controller Support
 category_31      category                          VR Support
 category_77      category                   Touch Only Option
 category_61      category                       HDR available
 category_72      category                 Chat Speech-to-text
 category_32      category            Steam Turn Notifications
 category_73      category                 Chat Text-to-speech
 category_54      category                             VR Only
 category_82      category         #category_contrast_controls
 category_71      category                 Narrated Game Menus
 category_81      category   #category_playable_without_vision
```

