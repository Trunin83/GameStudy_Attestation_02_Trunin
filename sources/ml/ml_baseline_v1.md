# ML GameStudy — Baseline ML

Дата: 04.12.2026 17:48

Scikit-learn: 1.9.1

Размер ML-выборки: 1895

Random state: 42

Целевая переменная: ln(1 + avg_daily_peak)


## 01_feature_sets

```text
feature_set  features_count
          A              13
          B              22
          C              79
```


## 02_train_test_split

```text
sample  rows  share_pct
 Train  1516       80.0
  Test   379       20.0
```


## 03_missing_values

```text
       feature  missing_count
game_age_years              1
       is_free              0
       genre_1              0
       genre_2              0
       genre_3              0
       genre_4              0
       genre_9              0
      genre_18              0
      genre_23              0
      genre_25              0
      genre_28              0
      genre_29              0
      genre_70              0
    category_1              0
    category_2              0
    category_8              0
    category_9              0
   category_13              0
   category_14              0
   category_15              0
   category_16              0
   category_17              0
   category_18              0
   category_20              0
   category_22              0
   category_23              0
   category_24              0
   category_25              0
   category_27              0
   category_28              0
   category_29              0
   category_30              0
   category_31              0
   category_32              0
   category_35              0
   category_36              0
   category_37              0
   category_38              0
   category_39              0
   category_40              0
   category_41              0
   category_42              0
   category_43              0
   category_44              0
   category_47              0
   category_48              0
   category_49              0
   category_51              0
   category_52              0
   category_53              0
   category_54              0
   category_55              0
   category_56              0
   category_57              0
   category_58              0
   category_59              0
   category_60              0
   category_61              0
   category_62              0
   category_63              0
   category_64              0
   category_65              0
   category_66              0
   category_67              0
   category_68              0
   category_69              0
   category_70              0
   category_71              0
   category_72              0
   category_73              0
   category_74              0
   category_75              0
   category_76              0
   category_77              0
   category_78              0
   category_79              0
   category_80              0
   category_81              0
   category_82              0
```


## 04_cv_results

```text
feature_set             model  features_count  mae_log_mean  mae_log_std  rmse_log_mean  r2_log_mean  r2_log_std  mae_ccu_mean  rmse_ccu_mean  train_r2_mean  fit_time_mean
          C             Lasso              79       1.11817      0.02720        1.46186      0.21715     0.02494    4909.16760    37966.43852        0.32861        0.01630
          C             Ridge              79       1.12484      0.02508        1.47666      0.20123     0.02318    4963.46387    38026.05817        0.33344        0.00868
          C Linear Regression              79       1.12501      0.02510        1.47693      0.20094     0.02313    4964.59896    38028.32309        0.33344        0.02068
          B             Lasso              22       1.22851      0.03626        1.58253      0.08279     0.03349    5046.59772    38837.52758        0.12754        0.00528
          B             Ridge              22       1.22957      0.03841        1.58573      0.07906     0.03567    5049.48539    38828.52864        0.12845        0.00419
          B Linear Regression              22       1.22960      0.03842        1.58578      0.07901     0.03569    5049.53456    38828.40942        0.12845        0.00227
          B      Dummy Median              22       1.23967      0.04107        1.70763     -0.06749     0.03030    5039.86276    38940.33699       -0.06232        0.00203
          A      Dummy Median              13       1.23967      0.04107        1.70763     -0.06749     0.03030    5039.86276    38940.33699       -0.06232        0.04803
          C      Dummy Median              79       1.23967      0.04107        1.70763     -0.06749     0.03030    5039.86276    38940.33699       -0.06232        0.01099
          A             Lasso              13       1.26240      0.02839        1.63515      0.02078     0.02800    5055.30018    38886.56595        0.05611        0.00727
          A             Ridge              13       1.26251      0.02851        1.63642      0.01922     0.03052    5056.57191    38883.21310        0.05666        0.00856
          A Linear Regression              13       1.26252      0.02850        1.63644      0.01920     0.03053    5056.59262    38883.17988        0.05666        0.01162
```


## 05_fold_results

```text
feature_set             model  fold  mae_log   r2_log
          A      Dummy Median     1  1.31561 -0.09694
          A      Dummy Median     2  1.21147 -0.07420
          A      Dummy Median     3  1.21479 -0.01212
          A      Dummy Median     4  1.25048 -0.09175
          A      Dummy Median     5  1.20599 -0.06244
          A Linear Regression     1  1.30711  0.02450
          A Linear Regression     2  1.23747  0.05104
          A Linear Regression     3  1.28472 -0.03254
          A Linear Regression     4  1.23520  0.04693
          A Linear Regression     5  1.24811  0.00604
          A             Ridge     1  1.30711  0.02453
          A             Ridge     2  1.23745  0.05107
          A             Ridge     3  1.28471 -0.03249
          A             Ridge     4  1.23521  0.04693
          A             Ridge     5  1.24808  0.00609
          A             Lasso     1  1.30764  0.02697
          A             Lasso     2  1.23822  0.04904
          A             Lasso     3  1.28355 -0.02730
          A             Lasso     4  1.23579  0.04601
          A             Lasso     5  1.24679  0.00916
          B      Dummy Median     1  1.31561 -0.09694
          B      Dummy Median     2  1.21147 -0.07420
          B      Dummy Median     3  1.21479 -0.01212
          B      Dummy Median     4  1.25048 -0.09175
          B      Dummy Median     5  1.20599 -0.06244
          B Linear Regression     1  1.29262  0.06932
          B Linear Regression     2  1.20049  0.10390
          B Linear Regression     3  1.25408  0.01507
          B Linear Regression     4  1.18903  0.08960
          B Linear Regression     5  1.21178  0.11714
          B             Ridge     1  1.29259  0.06934
          B             Ridge     2  1.20044  0.10399
          B             Ridge     3  1.25401  0.01516
          B             Ridge     4  1.18904  0.08966
          B             Ridge     5  1.21177  0.11714
          B             Lasso     1  1.28833  0.07444
          B             Lasso     2  1.19982  0.10662
          B             Lasso     3  1.25126  0.02254
          B             Lasso     4  1.19150  0.09221
          B             Lasso     5  1.21165  0.11817
          C      Dummy Median     1  1.31561 -0.09694
          C      Dummy Median     2  1.21147 -0.07420
          C      Dummy Median     3  1.21479 -0.01212
          C      Dummy Median     4  1.25048 -0.09175
          C      Dummy Median     5  1.20599 -0.06244
          C Linear Regression     1  1.17326  0.22661
          C Linear Regression     2  1.11561  0.19037
          C Linear Regression     3  1.11085  0.16180
          C Linear Regression     4  1.10198  0.21939
          C Linear Regression     5  1.12333  0.20654
          C             Ridge     1  1.17307  0.22685
          C             Ridge     2  1.11542  0.19067
          C             Ridge     3  1.11082  0.16195
          C             Ridge     4  1.10181  0.21974
          C             Ridge     5  1.12309  0.20696
          C             Lasso     1  1.17121  0.23967
          C             Lasso     2  1.10140  0.20941
          C             Lasso     3  1.11194  0.17164
          C             Lasso     4  1.09554  0.23325
          C             Lasso     5  1.11078  0.23175
```


## 06_ablation

```text
            model       A       B       C  improvement_B_vs_A_pct  improvement_C_vs_A_pct
     Dummy Median 1.23967 1.23967 1.23967                 0.00000                 0.00000
            Lasso 1.26240 1.22851 1.11817                 2.68438                11.42474
Linear Regression 1.26252 1.22960 1.12501                 2.60748                10.89213
            Ridge 1.26251 1.22957 1.12484                 2.60926                10.90429
```


## 07_overfitting

```text
feature_set             model  train_r2_mean  r2_log_mean  r2_gap
          C Linear Regression        0.33344      0.20094 0.13250
          C             Ridge        0.33344      0.20123 0.13220
          C             Lasso        0.32861      0.21715 0.11146
          B Linear Regression        0.12845      0.07901 0.04945
          B             Ridge        0.12845      0.07906 0.04940
          B             Lasso        0.12754      0.08279 0.04475
          A Linear Regression        0.05666      0.01920 0.03746
          A             Ridge        0.05666      0.01922 0.03743
          A             Lasso        0.05611      0.02078 0.03534
          B      Dummy Median       -0.06232     -0.06749 0.00517
          A      Dummy Median       -0.06232     -0.06749 0.00517
          C      Dummy Median       -0.06232     -0.06749 0.00517
```

