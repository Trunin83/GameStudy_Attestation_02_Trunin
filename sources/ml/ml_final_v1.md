# ML GameStudy — Final Classical ML

Дата: 06.12.2026 21:48

Selected model: Hist Gradient Boosting

SHAP model: Random Forest

SHAP / Permutation rank correlation: 0.78149


## 01_shap_importance

```text
       feature  mean_abs_shap  mean_shap                                       description
   category_42        0.26293    0.01113               Remote Play on Tablet (category_42)
   category_38        0.18397   -0.00303                        Online Co-op (category_38)
   category_70        0.18379   -0.01129                      Surround Sound (category_70)
game_age_years        0.09846   -0.00327                     Возраст игры (game_age_years)
   category_35        0.09192    0.01166                    In-App Purchases (category_35)
   category_61        0.07258   -0.00492                       HDR available (category_61)
    category_9        0.06701    0.00433                                Co-op (category_9)
   category_57        0.05799   -0.00954        DualSense Controller Support (category_57)
   category_62        0.04718   -0.00189                      Family Sharing (category_62)
    category_1        0.03841    0.00596                         Multi-player (category_1)
   category_30        0.03810    0.00016                      Steam Workshop (category_30)
   category_23        0.02905    0.00462                         Steam Cloud (category_23)
   category_58        0.02808   -0.00464        DualSense Controller Support (category_58)
   category_29        0.02593   -0.00107                 Steam Trading Cards (category_29)
   category_41        0.02487    0.01671                Remote Play on Phone (category_41)
   category_69        0.02447    0.00073                        Stereo Sound (category_69)
       genre_3        0.01963   -0.00277                                     RPG (genre_3)
    category_8        0.01832    0.00264             Valve Anti-Cheat enabled (category_8)
      genre_25        0.01827   -0.00012                              Adventure (genre_25)
   category_44        0.01794    0.00970                Remote Play Together (category_44)
   category_27        0.01792   -0.00002          Cross-Platform Multiplayer (category_27)
   category_53        0.01692    0.00187                        VR Supported (category_53)
       is_free        0.01670    0.00284                         Бесплатная игра (is_free)
   category_67        0.01592   -0.00036                      Camera Comfort (category_67)
   category_64        0.01466   -0.00193                Adjustable Text Size (category_64)
      genre_28        0.01460    0.00123                             Simulation (genre_28)
       genre_1        0.01408   -0.00203                                  Action (genre_1)
    category_2        0.01277    0.00080                        Single-player (category_2)
   category_15        0.01256    0.00090                               Stats (category_15)
       genre_4        0.01207    0.00100                                  Casual (genre_4)
   category_66        0.01094    0.00247                  Color Alternatives (category_66)
   category_78        0.00981    0.00511               Adjustable Difficulty (category_78)
   category_39        0.00967    0.00518           Shared/Split Screen Co-op (category_39)
   category_17        0.00869    0.00004               Includes level editor (category_17)
   category_22        0.00811    0.00163                  Steam Achievements (category_22)
   category_43        0.00776   -0.00195                   Remote Play on TV (category_43)
      genre_29        0.00742    0.00117                  Massively Multiplayer (genre_29)
   category_79        0.00736    0.00077                        Save Anytime (category_79)
   category_28        0.00647    0.00049             Full controller support (category_28)
       genre_2        0.00600   -0.00004                                Strategy (genre_2)
      genre_23        0.00600    0.00026                                  Indie (genre_23)
   category_18        0.00589    0.00009          Partial Controller Support (category_18)
   category_68        0.00530   -0.00014              Custom Volume Controls (category_68)
   category_25        0.00528    0.00022                  Steam Leaderboards (category_25)
   category_36        0.00511    0.00019                          Online PvP (category_36)
   category_73        0.00489   -0.00112                 Chat Text-to-speech (category_73)
   category_59        0.00425   -0.00024             Steam Input API Support (category_59)
   category_56        0.00419    0.00213        DualShock Controller Support (category_56)
   category_74        0.00406    0.00077        Playable without Timed Input (category_74)
   category_24        0.00343    0.00057                 Shared/Split Screen (category_24)
   category_20        0.00327    0.00042                                 MMO (category_20)
   category_49        0.00327   -0.00009                                 PvP (category_49)
      genre_70        0.00288    0.00005                           Early Access (genre_70)
   category_55        0.00284    0.00032        DualShock Controller Support (category_55)
   category_48        0.00275   -0.00113                           LAN Co-op (category_48)
   category_60        0.00209   -0.00010                 Gamepad Recommended (category_60)
   category_47        0.00193   -0.00022                             LAN PvP (category_47)
   category_76        0.00171    0.00104                   Mouse Only Option (category_76)
   category_80        0.00166    0.00017 #category_playable_at_your_own_pace (category_80)
   category_75        0.00150    0.00013                Keyboard Only Option (category_75)
   category_65        0.00123    0.00052                    Subtitle Options (category_65)
   category_13        0.00106   -0.00003                  Captions available (category_13)
   category_63        0.00105   -0.00021                      Steam Timeline (category_63)
   category_37        0.00094    0.00061             Shared/Split Screen PvP (category_37)
   category_72        0.00072   -0.00004                 Chat Speech-to-text (category_72)
   category_71        0.00066   -0.00022                 Narrated Game Menus (category_71)
   category_52        0.00063   -0.00030          Tracked Controller Support (category_52)
      genre_18        0.00057   -0.00008                                 Sports (genre_18)
   category_77        0.00056    0.00004                   Touch Only Option (category_77)
       genre_9        0.00041   -0.00003                                  Racing (genre_9)
   category_16        0.00016    0.00006                 Includes Source SDK (category_16)
   category_31        0.00006   -0.00006                          VR Support (category_31)
   category_40        0.00000    0.00000                SteamVR Collectibles (category_40)
   category_14        0.00000    0.00000                Commentary available (category_14)
   category_32        0.00000    0.00000            Steam Turn Notifications (category_32)
   category_54        0.00000    0.00000                             VR Only (category_54)
   category_51        0.00000    0.00000                      Steam Workshop (category_51)
   category_81        0.00000    0.00000   #category_playable_without_vision (category_81)
   category_82        0.00000    0.00000         #category_contrast_controls (category_82)
```


## 02_shap_comparison

```text
       feature  mean_abs_shap  mean_shap                                       description  importance_mean  importance_rank  shap_rank  rank_difference
   category_42        0.26293    0.01113               Remote Play on Tablet (category_42)          0.06592              1.0        1.0              0.0
   category_38        0.18397   -0.00303                        Online Co-op (category_38)          0.01616              4.0        2.0              2.0
   category_70        0.18379   -0.01129                      Surround Sound (category_70)          0.04070              3.0        3.0              0.0
game_age_years        0.09846   -0.00327                     Возраст игры (game_age_years)          0.01599              5.0        4.0              1.0
   category_35        0.09192    0.01166                    In-App Purchases (category_35)          0.00994              7.0        5.0              2.0
   category_61        0.07258   -0.00492                       HDR available (category_61)          0.04203              2.0        6.0              4.0
    category_9        0.06701    0.00433                                Co-op (category_9)          0.00096             28.0        7.0             21.0
   category_57        0.05799   -0.00954        DualSense Controller Support (category_57)          0.00372             11.0        8.0              3.0
   category_62        0.04718   -0.00189                      Family Sharing (category_62)          0.01062              6.0        9.0              3.0
    category_1        0.03841    0.00596                         Multi-player (category_1)          0.00078             32.0       10.0             22.0
   category_30        0.03810    0.00016                      Steam Workshop (category_30)          0.00297             16.0       11.0              5.0
   category_23        0.02905    0.00462                         Steam Cloud (category_23)          0.00382             10.0       12.0              2.0
   category_58        0.02808   -0.00464        DualSense Controller Support (category_58)          0.00243             19.0       13.0              6.0
   category_29        0.02593   -0.00107                 Steam Trading Cards (category_29)          0.00364             12.0       14.0              2.0
   category_41        0.02487    0.01671                Remote Play on Phone (category_41)          0.00521              9.0       15.0              6.0
   category_69        0.02447    0.00073                        Stereo Sound (category_69)          0.00226             20.0       16.0              4.0
       genre_3        0.01963   -0.00277                                     RPG (genre_3)          0.00305             15.0       17.0              2.0
    category_8        0.01832    0.00264             Valve Anti-Cheat enabled (category_8)          0.00093             29.0       18.0             11.0
      genre_25        0.01827   -0.00012                              Adventure (genre_25)          0.00067             35.0       19.0             16.0
   category_44        0.01794    0.00970                Remote Play Together (category_44)          0.00551              8.0       20.0             12.0
   category_27        0.01792   -0.00002          Cross-Platform Multiplayer (category_27)         -0.00003             63.0       21.0             42.0
   category_53        0.01692    0.00187                        VR Supported (category_53)          0.00311             14.0       22.0              8.0
       is_free        0.01670    0.00284                         Бесплатная игра (is_free)          0.00353             13.0       23.0             10.0
   category_67        0.01592   -0.00036                      Camera Comfort (category_67)          0.00026             45.0       24.0             21.0
   category_64        0.01466   -0.00193                Adjustable Text Size (category_64)          0.00164             22.0       25.0              3.0
      genre_28        0.01460    0.00123                             Simulation (genre_28)          0.00125             25.0       26.0              1.0
       genre_1        0.01408   -0.00203                                  Action (genre_1)          0.00201             21.0       27.0              6.0
    category_2        0.01277    0.00080                        Single-player (category_2)          0.00113             26.0       28.0              2.0
   category_15        0.01256    0.00090                               Stats (category_15)          0.00062             37.0       29.0              8.0
       genre_4        0.01207    0.00100                                  Casual (genre_4)          0.00018             49.0       30.0             19.0
   category_66        0.01094    0.00247                  Color Alternatives (category_66)          0.00130             23.0       31.0              8.0
   category_78        0.00981    0.00511               Adjustable Difficulty (category_78)          0.00262             18.0       32.0             14.0
   category_39        0.00967    0.00518           Shared/Split Screen Co-op (category_39)          0.00272             17.0       33.0             16.0
   category_17        0.00869    0.00004               Includes level editor (category_17)          0.00038             43.0       34.0              9.0
   category_22        0.00811    0.00163                  Steam Achievements (category_22)          0.00081             31.0       35.0              4.0
   category_43        0.00776   -0.00195                   Remote Play on TV (category_43)          0.00111             27.0       36.0              9.0
      genre_29        0.00742    0.00117                  Massively Multiplayer (genre_29)          0.00070             33.0       37.0              4.0
   category_79        0.00736    0.00077                        Save Anytime (category_79)          0.00065             36.0       38.0              2.0
   category_28        0.00647    0.00049             Full controller support (category_28)         -0.00067             78.0       39.0             39.0
       genre_2        0.00600   -0.00004                                Strategy (genre_2)         -0.00052             76.0       40.0             36.0
      genre_23        0.00600    0.00026                                  Indie (genre_23)         -0.00094             79.0       41.0             38.0
   category_18        0.00589    0.00009          Partial Controller Support (category_18)          0.00022             48.0       42.0              6.0
   category_68        0.00530   -0.00014              Custom Volume Controls (category_68)          0.00042             42.0       43.0              1.0
   category_25        0.00528    0.00022                  Steam Leaderboards (category_25)          0.00036             44.0       44.0              0.0
   category_36        0.00511    0.00019                          Online PvP (category_36)         -0.00024             72.0       45.0             27.0
   category_73        0.00489   -0.00112                 Chat Text-to-speech (category_73)          0.00043             41.0       46.0              5.0
   category_59        0.00425   -0.00024             Steam Input API Support (category_59)          0.00055             38.0       47.0              9.0
   category_56        0.00419    0.00213        DualShock Controller Support (category_56)          0.00044             40.0       48.0              8.0
   category_74        0.00406    0.00077        Playable without Timed Input (category_74)          0.00089             30.0       49.0             19.0
   category_24        0.00343    0.00057                 Shared/Split Screen (category_24)          0.00125             24.0       50.0             26.0
   category_20        0.00327    0.00042                                 MMO (category_20)         -0.00008             69.0       51.0             18.0
   category_49        0.00327   -0.00009                                 PvP (category_49)         -0.00017             71.0       52.0             19.0
      genre_70        0.00288    0.00005                           Early Access (genre_70)         -0.00053             77.0       53.0             24.0
   category_55        0.00284    0.00032        DualShock Controller Support (category_55)          0.00047             39.0       54.0             15.0
   category_48        0.00275   -0.00113                           LAN Co-op (category_48)         -0.00006             66.0       55.0             11.0
   category_60        0.00209   -0.00010                 Gamepad Recommended (category_60)          0.00017             50.0       56.0              6.0
   category_47        0.00193   -0.00022                             LAN PvP (category_47)          0.00023             47.0       57.0             10.0
   category_76        0.00171    0.00104                   Mouse Only Option (category_76)         -0.00003             64.0       58.0              6.0
   category_80        0.00166    0.00017 #category_playable_at_your_own_pace (category_80)          0.00024             46.0       59.0             13.0
   category_75        0.00150    0.00013                Keyboard Only Option (category_75)         -0.00026             73.0       60.0             13.0
   category_65        0.00123    0.00052                    Subtitle Options (category_65)         -0.00043             74.0       61.0             13.0
   category_13        0.00106   -0.00003                  Captions available (category_13)          0.00001             54.0       62.0              8.0
   category_63        0.00105   -0.00021                      Steam Timeline (category_63)         -0.00047             75.0       63.0             12.0
   category_37        0.00094    0.00061             Shared/Split Screen PvP (category_37)          0.00068             34.0       64.0             30.0
   category_72        0.00072   -0.00004                 Chat Speech-to-text (category_72)          0.00009             52.0       65.0             13.0
   category_71        0.00066   -0.00022                 Narrated Game Menus (category_71)         -0.00007             67.0       66.0              1.0
   category_52        0.00063   -0.00030          Tracked Controller Support (category_52)          0.00001             55.0       67.0             12.0
      genre_18        0.00057   -0.00008                                 Sports (genre_18)         -0.00012             70.0       68.0              2.0
   category_77        0.00056    0.00004                   Touch Only Option (category_77)         -0.00004             65.0       69.0              4.0
       genre_9        0.00041   -0.00003                                  Racing (genre_9)          0.00013             51.0       70.0             19.0
   category_16        0.00016    0.00006                 Includes Source SDK (category_16)         -0.00007             68.0       71.0              3.0
   category_31        0.00006   -0.00006                          VR Support (category_31)          0.00000             58.5       72.0             13.5
   category_40        0.00000    0.00000                SteamVR Collectibles (category_40)          0.00000             58.5       76.0             17.5
   category_14        0.00000    0.00000                Commentary available (category_14)          0.00000             58.5       76.0             17.5
   category_32        0.00000    0.00000            Steam Turn Notifications (category_32)         -0.00000             62.0       76.0             14.0
   category_54        0.00000    0.00000                             VR Only (category_54)          0.00000             58.5       76.0             17.5
   category_51        0.00000    0.00000                      Steam Workshop (category_51)          0.00007             53.0       76.0             23.0
   category_81        0.00000    0.00000   #category_playable_without_vision (category_81)          0.00000             58.5       76.0             17.5
   category_82        0.00000    0.00000         #category_contrast_controls (category_82)          0.00000             58.5       76.0             17.5
```


## 03_shap_examples

```text
 app_id              game_name  avg_daily_peak  predicted_log  predicted_ccu  absolute_error  shap_position
 420530                OneShot    1.041212e+02        5.41317      223.34112    1.192199e+02            132
1549970 Aliens: Fireteam Elite    1.885353e+02        5.91726      370.39420    1.818588e+02            129
    730       Counter-Strike 2    1.238948e+06       11.31338    81909.57107    1.157039e+06            281
```


## 04_final_test

```text
                 model  mae_log  rmse_log   r2_log    mae_ccu      mse_ccu    rmse_ccu  mape_ccu_pct  median_ae_ccu   r2_ccu  spearman
          Dummy Median  1.19112   1.61549 -0.04291 2655.24656 1.079289e+08 10388.88237     143.09451      222.53784 -0.06077       NaN
                 Lasso  1.10605   1.43355  0.17877 2631.51721 1.024976e+08 10124.10848     194.79322      296.28130 -0.00739   0.40342
         Random Forest  1.07321   1.40314  0.21324 2554.17703 9.693797e+07  9845.70802     202.46581      239.29237  0.04725   0.42176
     Gradient Boosting  1.07916   1.42416  0.18949 2607.12389 1.016927e+08 10084.27906     157.13499      238.14975  0.00052   0.43409
Hist Gradient Boosting  1.09353   1.45216  0.15731 2598.04282 9.878170e+07  9938.89835     185.20673      250.76091  0.02913   0.40903
```


## 05_cv_vs_test

```text
                 model  mae_log  rmse_log   r2_log    mae_ccu      mse_ccu    rmse_ccu  mape_ccu_pct  median_ae_ccu   r2_ccu  spearman  mae_log_mean  r2_log_mean  mae_difference
          Dummy Median  1.19112   1.61549 -0.04291 2655.24656 1.079289e+08 10388.88237     143.09451      222.53784 -0.06077       NaN       1.23967     -0.06749        -0.04855
                 Lasso  1.10605   1.43355  0.17877 2631.51721 1.024976e+08 10124.10848     194.79322      296.28130 -0.00739   0.40342       1.11817      0.21715        -0.01212
         Random Forest  1.07321   1.40314  0.21324 2554.17703 9.693797e+07  9845.70802     202.46581      239.29237  0.04725   0.42176       1.10858      0.23425        -0.03537
     Gradient Boosting  1.07916   1.42416  0.18949 2607.12389 1.016927e+08 10084.27906     157.13499      238.14975  0.00052   0.43409       1.09293      0.21861        -0.01377
Hist Gradient Boosting  1.09353   1.45216  0.15731 2598.04282 9.878170e+07  9938.89835     185.20673      250.76091  0.02913   0.40903       1.09184      0.22445         0.00170
```

