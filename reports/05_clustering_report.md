# GameStudy — Иерархическая кластеризация жанровых и функциональных характеристик Steam

Дата формирования: 2026-12-17T05:54:39.477919+00:00

## Цель исследования

Выявление групп взаимосвязанных жанровых и функциональных характеристик компьютерных игр посредством машинного обучения без учителя.

## Конфигурация эксперимента

```json
{
  "experiment": "Steam Feature Clustering",
  "algorithm": "Hierarchical Agglomerative Clustering",
  "distance": "jaccard",
  "linkage": "average",
  "optimal_ordering": true,
  "objects": "Steam genre and category features",
  "games_count": 1895,
  "features_count": 77,
  "selected_features": [
    "genre_1",
    "genre_2",
    "genre_3",
    "genre_4",
    "genre_9",
    "genre_18",
    "genre_23",
    "genre_25",
    "genre_28",
    "genre_29",
    "genre_70",
    "category_1",
    "category_2",
    "category_8",
    "category_9",
    "category_13",
    "category_14",
    "category_15",
    "category_16",
    "category_17",
    "category_18",
    "category_20",
    "category_22",
    "category_23",
    "category_24",
    "category_25",
    "category_27",
    "category_28",
    "category_29",
    "category_30",
    "category_31",
    "category_32",
    "category_35",
    "category_36",
    "category_37",
    "category_38",
    "category_39",
    "category_40",
    "category_41",
    "category_42",
    "category_43",
    "category_44",
    "category_47",
    "category_48",
    "category_49",
    "category_51",
    "category_52",
    "category_53",
    "category_54",
    "category_55",
    "category_56",
    "category_57",
    "category_58",
    "category_59",
    "category_60",
    "category_61",
    "category_62",
    "category_63",
    "category_64",
    "category_65",
    "category_66",
    "category_67",
    "category_68",
    "category_69",
    "category_70",
    "category_71",
    "category_72",
    "category_73",
    "category_74",
    "category_75",
    "category_76",
    "category_77",
    "category_78",
    "category_79",
    "category_80",
    "category_81",
    "category_82"
  ],
  "excluded_constant_features": [],
  "evaluated_clusters": [
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15
  ],
  "best_n_clusters": 11,
  "silhouette_score": 0.08798934492258698,
  "target_used": false,
  "python_version": "3.12.10",
  "numpy_version": "2.5.4",
  "pandas_version": "3.1.0",
  "scipy_version": "1.18.1",
  "sklearn_version": "1.9.1"
}
```

## Размер исследовательской выборки

```json
{
  "games": 1895,
  "features": 77,
  "genres": 11,
  "categories": 66
}
```

## Сравнение вариантов кластеризации

```text
 n_clusters  silhouette  min_cluster_size  max_cluster_size  singleton_clusters
          2     0.07337                 1                76                   1
          3     0.07893                 1                71                   1
          4     0.08219                 1                67                   1
          5     0.08706                 1                63                   1
          6     0.08788                 1                60                   1
          7     0.08370                 1                60                   2
          8     0.07755                 1                57                   2
          9     0.08433                 1                57                   2
         10     0.07806                 1                56                   3
         11     0.08799                 1                54                   3
         12     0.08798                 1                52                   3
         13     0.08495                 1                51                   4
         14     0.08392                 1                51                   5
         15     0.08367                 1                49                   5
```

## Структура кластеров

```text
feature_group  Genre  Category
cluster                       
1                  8        46
2                  2         1
3                  1         0
4                  0         4
5                  0         5
6                  0         1
7                  0         2
8                  0         1
9                  0         2
10                 0         2
11                 0         2
```

## Состав кластеров

```text
        feature                          description feature_group  cluster  games_count
56  category_62                       Family Sharing      Category        1         1729
12   category_2                        Single-player      Category        1         1709
22  category_22                   Steam Achievements      Category        1         1492
23  category_23                          Steam Cloud      Category        1         1238
11   category_1                         Multi-player      Category        1         1018
0       genre_1                               Action         Genre        1          944
28  category_29                  Steam Trading Cards      Category        1          912
27  category_28              Full controller support      Category        1          821
6      genre_23                                Indie         Genre        1          773
7      genre_25                            Adventure         Genre        1          706
14   category_9                                Co-op      Category        1          703
8      genre_28                           Simulation         Genre        1          639
1       genre_2                             Strategy         Genre        1          630
2       genre_3                                  RPG         Genre        1          610
35  category_38                         Online Co-op      Category        1          598
44  category_49                                  PvP      Category        1          570
33  category_36                           Online PvP      Category        1          548
49  category_55         DualShock Controller Support      Category        1          462
51  category_57         DualSense Controller Support      Category        1          435
20  category_18           Partial Controller Support      Category        1          389
3       genre_4                               Casual         Genre        1          362
62  category_68               Custom Volume Controls      Category        1          360
52  category_58         DualSense Controller Support      Category        1          354
29  category_30                       Steam Workshop      Category        1          352
50  category_56         DualShock Controller Support      Category        1          332
39  category_42                Remote Play on Tablet      Category        1          319
32  category_35                     In-App Purchases      Category        1          314
63  category_69                         Stereo Sound      Category        1          312
68  category_74         Playable without Timed Input      Category        1          286
26  category_27           Cross-Platform Multiplayer      Category        1          280
72  category_78                Adjustable Difficulty      Category        1          254
61  category_67                       Camera Comfort      Category        1          244
40  category_43                    Remote Play on TV      Category        1          243
38  category_41                 Remote Play on Phone      Category        1          216
73  category_79                         Save Anytime      Category        1          211
64  category_70                       Surround Sound      Category        1          199
19  category_17                Includes level editor      Category        1          197
41  category_44                 Remote Play Together      Category        1          193
24  category_24                  Shared/Split Screen      Category        1          191
9      genre_29                Massively Multiplayer         Genre        1          174
25  category_25                   Steam Leaderboards      Category        1          172
60  category_66                   Color Alternatives      Category        1          160
17  category_15                                Stats      Category        1          149
36  category_39            Shared/Split Screen Co-op      Category        1          136
21  category_20                                  MMO      Category        1          132
34  category_37              Shared/Split Screen PvP      Category        1          130
58  category_64                 Adjustable Text Size      Category        1          128
69  category_75                 Keyboard Only Option      Category        1          107
55  category_61                        HDR available      Category        1          100
70  category_76                    Mouse Only Option      Category        1           96
59  category_65                     Subtitle Options      Category        1           93
15  category_13                   Captions available      Category        1           83
53  category_59              Steam Input API Support      Category        1           67
71  category_77                    Touch Only Option      Category        1           27
54  category_60                  Gamepad Recommended      Category        2           84
5      genre_18                               Sports         Genre        2           81
4       genre_9                               Racing         Genre        2           75
10     genre_70                         Early Access         Genre        3          127
13   category_8             Valve Anti-Cheat enabled      Category        4           46
16  category_14                 Commentary available      Category        4           13
18  category_16                  Includes Source SDK      Category        4           13
57  category_63                       Steam Timeline      Category        4           10
47  category_53                         VR Supported      Category        5           40
46  category_52           Tracked Controller Support      Category        5           29
30  category_31                           VR Support      Category        5           10
48  category_54                              VR Only      Category        5            9
37  category_40                 SteamVR Collectibles      Category        5            2
31  category_32             Steam Turn Notifications      Category        6            9
43  category_48                            LAN Co-op      Category        7           83
42  category_47                              LAN PvP      Category        7           67
45  category_51                       Steam Workshop      Category        8           15
65  category_71                  Narrated Game Menus      Category        9           21
75  category_81    #category_playable_without_vision      Category        9            3
66  category_72                  Chat Speech-to-text      Category       10           13
67  category_73                  Chat Text-to-speech      Category       10           10
74  category_80  #category_playable_at_your_own_pace      Category       11           47
76  category_82          #category_contrast_controls      Category       11           16
```

## Внутрикластерное сходство

```text
 cluster  features_count  mean_similarity  min_similarity  max_similarity
       1              54          0.13178         0.00000         0.96140
       2               3          0.17423         0.08163         0.31092
       3               1              NaN             NaN             NaN
       4               4          0.10285         0.05357         0.18182
       5               5          0.13438         0.00000         0.35294
       6               1              NaN             NaN             NaN
       7               2          0.51515         0.51515         0.51515
       8               1              NaN             NaN             NaN
       9               2          0.09091         0.09091         0.09091
      10               2          0.43750         0.43750         0.43750
      11               2          0.16667         0.16667         0.16667
```

## Графические материалы

```json
[
  "outputs/clustering/dendrogram.png",
  "outputs/clustering/silhouette_score.png",
  "outputs/clustering/cluster_structure.png",
  "outputs/clustering/clustered_heatmap.png",
  "outputs/clustering/cluster_quality.png"
]
```

## Выводы

- Сформировано 11 кластеров.
- Silhouette Score: 0.08799.
- Крупнейший кластер объединяет 54 признака из 77 исследованных.
- Среднее внутрикластерное сходство крупнейшего кластера составляет 0.132.
- Выявлены локальные группы взаимосвязанных жанровых и функциональных характеристик.
- Полученное разбиение характеризуется выраженной неоднородностью.

## Ограничения исследования

- Кластеризация основана исключительно на совместной встречаемости признаков.
- Метаданные Steam не обеспечивают полного описания содержания игрового процесса.
- Статистическое сходство не доказывает семантическую эквивалентность характеристик.
- Результаты зависят от выбранной метрики расстояния и метода объединения кластеров.
- Целевая переменная CCU не используется.

## Следующие шаги

- Сравнение альтернативных методов иерархической кластеризации.
- Исследование внутренней структуры крупнейшего кластера.
- Переход к нейросетевому анализу игровых сущностей GameStudy Taxonomy.
