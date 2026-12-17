# GameStudy — Multilingual Semantic Retrieval Experiment

Дата формирования: 2026-12-11T21:33:03.584963+00:00

## Цель исследования

Исследование мультиязычного семантического поиска игровых сущностей и сравнение с TF-IDF Baseline.

## 1. Конфигурация эксперимента

```json
{
  "model_id": "intfloat/multilingual-e5-small",
  "device": "cpu",
  "sentence_transformers_version": "6.3.0",
  "torch_version": "2.15.0",
  "chunk_words": 60,
  "chunk_overlap": 15,
  "representations": {
    "T1": "text_t1",
    "T2": "text_t2",
    "T3": "text_t3"
  },
  "aggregation": "max_cosine_similarity",
  "normalized_embeddings": true
}
```

## 2. Фрагментация корпуса

```text
 app_id         game_name  corpus_id  chunks  mean_chunk_words
    570            Dota 2    A_SHORT       1         57.000000
    570            Dota 2 B_EXTENDED       6         52.666667
 394360 Hearts of Iron IV    A_SHORT       1         40.000000
 394360 Hearts of Iron IV B_EXTENDED       5         57.000000
 413150    Stardew Valley    A_SHORT       1         43.000000
 413150    Stardew Valley B_EXTENDED      14         58.428571
```

## 3. Производительность модели

```text
representation  entities  dimensions  elapsed_seconds
            T1      1423         384         6.563884
            T2      1423         384         9.287274
            T3      1423         384        14.566924
```

## 4. Параметры результатов

```json
{
  "entities": 1423,
  "chunks": 28,
  "candidate_scores": 25614,
  "passage_elapsed_seconds": 1.1289136999994298
}
```

## 5. Сравнение методов Top-K

```text
 app_id         game_name  corpus_id representation  top_k  semantic_candidates  lexical_candidates  common_candidates  semantic_only  jaccard  semantic_pilot_candidates  lexical_pilot_candidates
    570            Dota 2    A_SHORT             T1     10                   10                  10                  2              8 0.111111                          1                         0
    570            Dota 2    A_SHORT             T1     20                   20                  17                  3             17 0.088235                          2                         1
    570            Dota 2    A_SHORT             T1     50                   50                  17                  4             46 0.063492                          4                         1
    570            Dota 2    A_SHORT             T1    100                  100                  17                  5             95 0.044643                          7                         1
    570            Dota 2    A_SHORT             T2     10                   10                  10                  0             10 0.000000                          1                         0
    570            Dota 2    A_SHORT             T2     20                   20                  17                  0             20 0.000000                          2                         1
    570            Dota 2    A_SHORT             T2     50                   50                  17                  1             49 0.015152                          7                         1
    570            Dota 2    A_SHORT             T2    100                  100                  17                  3             97 0.026316                         12                         1
    570            Dota 2    A_SHORT             T3     10                   10                  10                  0             10 0.000000                          1                         0
    570            Dota 2    A_SHORT             T3     20                   20                  17                  1             19 0.027778                          1                         1
    570            Dota 2    A_SHORT             T3     50                   50                  17                  2             48 0.030769                          2                         1
    570            Dota 2    A_SHORT             T3    100                  100                  17                  3             97 0.026316                          7                         1
    570            Dota 2 B_EXTENDED             T1     10                   10                  10                  3              7 0.176471                          1                         1
    570            Dota 2 B_EXTENDED             T1     20                   20                  21                  3             17 0.078947                          1                         4
    570            Dota 2 B_EXTENDED             T1     50                   50                  50                 11             39 0.123596                          5                        10
    570            Dota 2 B_EXTENDED             T1    100                  100                 100                 36             64 0.219512                         10                        11
    570            Dota 2 B_EXTENDED             T2     10                   10                  10                  2              8 0.111111                          0                         1
    570            Dota 2 B_EXTENDED             T2     20                   20                  21                  4             16 0.108108                          2                         4
    570            Dota 2 B_EXTENDED             T2     50                   50                  50                 13             37 0.149425                          6                        10
    570            Dota 2 B_EXTENDED             T2    100                  100                 100                 37             63 0.226994                         15                        11
    570            Dota 2 B_EXTENDED             T3     10                   10                  10                  2              8 0.111111                          0                         1
    570            Dota 2 B_EXTENDED             T3     20                   20                  21                  3             17 0.078947                          1                         4
    570            Dota 2 B_EXTENDED             T3     50                   50                  50                 13             37 0.149425                          4                        10
    570            Dota 2 B_EXTENDED             T3    100                  100                 100                 36             64 0.219512                          9                        11
 394360 Hearts of Iron IV    A_SHORT             T1     10                   10                  10                  0             10 0.000000                          0                         1
 394360 Hearts of Iron IV    A_SHORT             T1     20                   20                  20                  1             19 0.025641                          2                         2
 394360 Hearts of Iron IV    A_SHORT             T1     50                   50                  50                 17             33 0.204819                          4                         9
 394360 Hearts of Iron IV    A_SHORT             T1    100                  100                  56                 30             70 0.238095                         10                         9
 394360 Hearts of Iron IV    A_SHORT             T2     10                   10                  10                  0             10 0.000000                          1                         1
 394360 Hearts of Iron IV    A_SHORT             T2     20                   20                  20                  2             18 0.052632                          2                         2
 394360 Hearts of Iron IV    A_SHORT             T2     50                   50                  50                 12             38 0.136364                          5                         9
 394360 Hearts of Iron IV    A_SHORT             T2    100                  100                  56                 23             77 0.172932                         11                         9
 394360 Hearts of Iron IV    A_SHORT             T3     10                   10                  10                  1              9 0.052632                          1                         1
 394360 Hearts of Iron IV    A_SHORT             T3     20                   20                  20                  2             18 0.052632                          1                         2
 394360 Hearts of Iron IV    A_SHORT             T3     50                   50                  50                 10             40 0.111111                          5                         9
 394360 Hearts of Iron IV    A_SHORT             T3    100                  100                  56                 18             82 0.130435                          6                         9
 394360 Hearts of Iron IV B_EXTENDED             T1     10                   10                  11                  2              8 0.105263                          1                         1
 394360 Hearts of Iron IV B_EXTENDED             T1     20                   20                  20                  7             13 0.212121                          2                         1
 394360 Hearts of Iron IV B_EXTENDED             T1     50                   50                  52                 16             34 0.186047                          2                         1
 394360 Hearts of Iron IV B_EXTENDED             T1    100                  100                 101                 35             65 0.210843                          9                        11
 394360 Hearts of Iron IV B_EXTENDED             T2     10                   10                  11                  3              7 0.166667                          1                         1
 394360 Hearts of Iron IV B_EXTENDED             T2     20                   20                  20                  6             14 0.176471                          1                         1
 394360 Hearts of Iron IV B_EXTENDED             T2     50                   50                  52                 14             36 0.159091                          3                         1
 394360 Hearts of Iron IV B_EXTENDED             T2    100                  100                 101                 31             69 0.182353                          9                        11
 394360 Hearts of Iron IV B_EXTENDED             T3     10                   10                  11                  1              9 0.050000                          1                         1
 394360 Hearts of Iron IV B_EXTENDED             T3     20                   20                  20                  2             18 0.052632                          1                         1
 394360 Hearts of Iron IV B_EXTENDED             T3     50                   50                  52                  9             41 0.096774                          4                         1
 394360 Hearts of Iron IV B_EXTENDED             T3    100                  100                 101                 34             66 0.203593                          5                        11
 413150    Stardew Valley    A_SHORT             T1     10                   10                  10                  1              9 0.052632                          1                         1
 413150    Stardew Valley    A_SHORT             T1     20                   20                  15                  1             19 0.029412                          2                         1
 413150    Stardew Valley    A_SHORT             T1     50                   50                  15                  1             49 0.015625                          4                         1
 413150    Stardew Valley    A_SHORT             T1    100                  100                  15                  2             98 0.017699                          9                         1
 413150    Stardew Valley    A_SHORT             T2     10                   10                  10                  0             10 0.000000                          0                         1
 413150    Stardew Valley    A_SHORT             T2     20                   20                  15                  1             19 0.029412                          0                         1
 413150    Stardew Valley    A_SHORT             T2     50                   50                  15                  2             48 0.031746                          3                         1
 413150    Stardew Valley    A_SHORT             T2    100                  100                  15                  2             98 0.017699                          7                         1
 413150    Stardew Valley    A_SHORT             T3     10                   10                  10                  1              9 0.052632                          0                         1
 413150    Stardew Valley    A_SHORT             T3     20                   20                  15                  1             19 0.029412                          0                         1
 413150    Stardew Valley    A_SHORT             T3     50                   50                  15                  1             49 0.015625                          2                         1
 413150    Stardew Valley    A_SHORT             T3    100                  100                  15                  2             98 0.017699                          5                         1
 413150    Stardew Valley B_EXTENDED             T1     10                   10                  10                  2              8 0.111111                          1                         2
 413150    Stardew Valley B_EXTENDED             T1     20                   20                  20                  4             16 0.111111                          2                         2
 413150    Stardew Valley B_EXTENDED             T1     50                   50                  50                 10             40 0.111111                          3                         9
 413150    Stardew Valley B_EXTENDED             T1    100                  100                 100                 20             80 0.111111                          6                        12
 413150    Stardew Valley B_EXTENDED             T2     10                   10                  10                  3              7 0.176471                          1                         2
 413150    Stardew Valley B_EXTENDED             T2     20                   20                  20                  4             16 0.111111                          2                         2
 413150    Stardew Valley B_EXTENDED             T2     50                   50                  50                 11             39 0.123596                          3                         9
 413150    Stardew Valley B_EXTENDED             T2    100                  100                 100                 20             80 0.111111                          6                        12
 413150    Stardew Valley B_EXTENDED             T3     10                   10                  10                  2              8 0.111111                          1                         2
 413150    Stardew Valley B_EXTENDED             T3     20                   20                  20                  3             17 0.081081                          1                         2
 413150    Stardew Valley B_EXTENDED             T3     50                   50                  50                  6             44 0.063830                          3                         9
 413150    Stardew Valley B_EXTENDED             T3    100                  100                 100                 16             84 0.086957                          4                        12
```

## 6. Наиболее релевантные кандидаты

```text
 entity_id class_id                                   name_ru  in_pilot  app_id         game_name  corpus_id representation  similarity          best_chunk_id  rank
GST-000325       DY                        Изменение метаигры     False     570            Dota 2    A_SHORT             T1    0.823869       570_A_SHORT_0000     1
GST-000488       DP        Масштабируемость игрового процесса     False     570            Dota 2    A_SHORT             T1    0.814012       570_A_SHORT_0000     2
GST-000023       GE                            Игровой ресурс      True     570            Dota 2    A_SHORT             T1    0.813596       570_A_SHORT_0000     3
GST-001340       GD                          Героическая роль     False     570            Dota 2    A_SHORT             T1    0.812524       570_A_SHORT_0000     4
GST-000191       GS                  Система игрового времени     False     570            Dota 2    A_SHORT             T1    0.810922       570_A_SHORT_0000     5
GST-001063       GM                     Турнирное продвижение     False     570            Dota 2    A_SHORT             T1    0.810908       570_A_SHORT_0000     6
GST-000711       PE                     Эвристика доступности     False     570            Dota 2    A_SHORT             T1    0.809842       570_A_SHORT_0000     7
GST-000373       DP                       Иерархичность целей     False     570            Dota 2    A_SHORT             T1    0.809782       570_A_SHORT_0000     8
GST-001285       GD                            Иерархия целей     False     570            Dota 2    A_SHORT             T1    0.809782       570_A_SHORT_0000     9
GST-001419       GD             Развивающиеся отношения с NPC     False     570            Dota 2    A_SHORT             T1    0.807740       570_A_SHORT_0000    10
GST-000846       TS                Выделенные игровые серверы     False     570            Dota 2    A_SHORT             T1    0.807615       570_A_SHORT_0000    11
GST-000138       GE                          Игровой документ     False     570            Dota 2    A_SHORT             T1    0.807567       570_A_SHORT_0000    12
GST-000878       TS              Аналитика в реальном времени     False     570            Dota 2    A_SHORT             T1    0.806916       570_A_SHORT_0000    13
GST-000243       GS                  Система боевых пропусков     False     570            Dota 2    A_SHORT             T1    0.806140       570_A_SHORT_0000    14
GST-001287       GD                Альтернативные пути к цели     False     570            Dota 2    A_SHORT             T1    0.805815       570_A_SHORT_0000    15
GST-001282       GD                        Ежедневные задания     False     570            Dota 2    A_SHORT             T1    0.805213       570_A_SHORT_0000    16
GST-000215       GS                    Система игровых знаний     False     570            Dota 2    A_SHORT             T1    0.803037       570_A_SHORT_0000    17
GST-000808       TS                    Эволюционные алгоритмы     False     570            Dota 2    A_SHORT             T1    0.802668       570_A_SHORT_0000    18
GST-001179       GI              Многостороннее соперничество     False     570            Dota 2    A_SHORT             T1    0.802175       570_A_SHORT_0000    19
GST-001413       GD               Временное окно возможностей      True     570            Dota 2    A_SHORT             T1    0.801483       570_A_SHORT_0000    20
GST-001282       GD                        Ежедневные задания     False     570            Dota 2    A_SHORT             T2    0.793344       570_A_SHORT_0000     1
GST-001127       GM                   Изменение игровой среды     False     570            Dota 2    A_SHORT             T2    0.787767       570_A_SHORT_0000     2
GST-000876       TS                 Аналитика игровых событий     False     570            Dota 2    A_SHORT             T2    0.784897       570_A_SHORT_0000     3
GST-000134       GE                           Игровое событие     False     570            Dota 2    A_SHORT             T2    0.783617       570_A_SHORT_0000     4
GST-001187       GI                                Обсуждение     False     570            Dota 2    A_SHORT             T2    0.783558       570_A_SHORT_0000     5
GST-000363       DY      Возникновение новых игровых ситуаций     False     570            Dota 2    A_SHORT             T2    0.783526       570_A_SHORT_0000     6
GST-001340       GD                          Героическая роль     False     570            Dota 2    A_SHORT             T2    0.783005       570_A_SHORT_0000     7
GST-000023       GE                            Игровой ресурс      True     570            Dota 2    A_SHORT             T2    0.782190       570_A_SHORT_0000     8
GST-000038       GE                                      Ранг     False     570            Dota 2    A_SHORT             T2    0.781594       570_A_SHORT_0000     9
GST-001066       GM                                    Защита     False     570            Dota 2    A_SHORT             T2    0.780661       570_A_SHORT_0000    10
GST-001320       GD                                   Фарминг     False     570            Dota 2    A_SHORT             T2    0.779012       570_A_SHORT_0000    11
GST-000858       TS          Воспроизведение игровых действий     False     570            Dota 2    A_SHORT             T2    0.778740       570_A_SHORT_0000    12
GST-001065       GM                                     Атака     False     570            Dota 2    A_SHORT             T2    0.778102       570_A_SHORT_0000    13
GST-001306       GD               Серия ежедневной активности      True     570            Dota 2    A_SHORT             T2    0.777685       570_A_SHORT_0000    14
GST-000096       GE                            Точка интереса     False     570            Dota 2    A_SHORT             T2    0.776751       570_A_SHORT_0000    15
GST-000215       GS                    Система игровых знаний     False     570            Dota 2    A_SHORT             T2    0.776334       570_A_SHORT_0000    16
GST-001128       GM                 Постоянное изменение мира     False     570            Dota 2    A_SHORT             T2    0.776177       570_A_SHORT_0000    17
GST-000480       DP                Уважение времени участника     False     570            Dota 2    A_SHORT             T2    0.775886       570_A_SHORT_0000    18
GST-000010       GE                                     Титул     False     570            Dota 2    A_SHORT             T2    0.775671       570_A_SHORT_0000    19
GST-000711       PE                     Эвристика доступности     False     570            Dota 2    A_SHORT             T2    0.775654       570_A_SHORT_0000    20
GST-001127       GM                   Изменение игровой среды     False     570            Dota 2    A_SHORT             T3    0.792282       570_A_SHORT_0000     1
GST-001325       GD                Ежедневный цикл активности     False     570            Dota 2    A_SHORT             T3    0.788991       570_A_SHORT_0000     2
GST-001242       GI       Создание пользовательского контента      True     570            Dota 2    A_SHORT             T3    0.786667       570_A_SHORT_0000     3
GST-000008       GE                            Профиль игрока     False     570            Dota 2    A_SHORT             T3    0.786438       570_A_SHORT_0000     4
GST-001419       GD             Развивающиеся отношения с NPC     False     570            Dota 2    A_SHORT             T3    0.785423       570_A_SHORT_0000     5
GST-001284       GD                 Коллективная великая цель     False     570            Dota 2    A_SHORT             T3    0.785108       570_A_SHORT_0000     6
GST-000876       TS                 Аналитика игровых событий     False     570            Dota 2    A_SHORT             T3    0.784995       570_A_SHORT_0000     7
GST-001282       GD                        Ежедневные задания     False     570            Dota 2    A_SHORT             T3    0.783104       570_A_SHORT_0000     8
GST-001350       GD                Динамическое повествование     False     570            Dota 2    A_SHORT             T3    0.782836       570_A_SHORT_0000     9
GST-001417       GD                    Адаптивный игровой мир     False     570            Dota 2    A_SHORT             T3    0.782796       570_A_SHORT_0000    10
GST-001278       GD                            Метапрогрессия     False     570            Dota 2    A_SHORT             T3    0.782468       570_A_SHORT_0000    11
GST-001131       GM               Формирование нового события     False     570            Dota 2    A_SHORT             T3    0.782427       570_A_SHORT_0000    12
GST-000877       TS                   Поведенческая аналитика     False     570            Dota 2    A_SHORT             T3    0.782055       570_A_SHORT_0000    13
GST-000859       TS         Интерактивная визуализация данных     False     570            Dota 2    A_SHORT             T3    0.781744       570_A_SHORT_0000    14
GST-000223       GS                   Система обучения игрока     False     570            Dota 2    A_SHORT             T3    0.781057       570_A_SHORT_0000    15
GST-000350       DY               Рост разнообразия поведения     False     570            Dota 2    A_SHORT             T3    0.780977       570_A_SHORT_0000    16
GST-000298       DY                    Обострение конкуренции     False     570            Dota 2    A_SHORT             T3    0.780877       570_A_SHORT_0000    17
GST-000453       DP          Последовательность игрового мира     False     570            Dota 2    A_SHORT             T3    0.779993       570_A_SHORT_0000    18
GST-000488       DP        Масштабируемость игрового процесса     False     570            Dota 2    A_SHORT             T3    0.779710       570_A_SHORT_0000    19
GST-000215       GS                    Система игровых знаний     False     570            Dota 2    A_SHORT             T3    0.779694       570_A_SHORT_0000    20
GST-000205       GS                Система подбора участников     False     570            Dota 2 B_EXTENDED             T1    0.896428    570_B_EXTENDED_0225     1
GST-001062       GM                         Подбор соперников     False     570            Dota 2 B_EXTENDED             T1    0.869851    570_B_EXTENDED_0225     2
GST-000145       GS            Система навыков и способностей     False     570            Dota 2 B_EXTENDED             T1    0.869560    570_B_EXTENDED_0225     3
GST-000204       GS                         Турнирная система     False     570            Dota 2 B_EXTENDED             T1    0.866982    570_B_EXTENDED_0225     4
GST-000201       GS                            Боевая система      True     570            Dota 2 B_EXTENDED             T1    0.862677    570_B_EXTENDED_0225     5
GST-000202       GS                      Система соревнований     False     570            Dota 2 B_EXTENDED             T1    0.858893    570_B_EXTENDED_0225     6
GST-000152       GS                        Система достижений     False     570            Dota 2 B_EXTENDED             T1    0.858800    570_B_EXTENDED_0225     7
GST-000671       PE          Удовлетворённость игровым опытом     False     570            Dota 2 B_EXTENDED             T1    0.858125    570_B_EXTENDED_0225     8
GST-000049       GE                                     Навык     False     570            Dota 2 B_EXTENDED             T1    0.856418    570_B_EXTENDED_0225     9
GST-000207       GS                Система баланса участников     False     570            Dota 2 B_EXTENDED             T1    0.853261    570_B_EXTENDED_0225    10
GST-000233       GS                    Система управления NPC     False     570            Dota 2 B_EXTENDED             T1    0.852871    570_B_EXTENDED_0225    11
GST-000238       GS          Рекомендательная игровая система     False     570            Dota 2 B_EXTENDED             T1    0.852450    570_B_EXTENDED_0225    12
GST-000221       GS                    Система комбинирования     False     570            Dota 2 B_EXTENDED             T1    0.852096    570_B_EXTENDED_0225    13
GST-000851       TS              Алгоритмы подбора участников     False     570            Dota 2 B_EXTENDED             T1    0.848254    570_B_EXTENDED_0225    14
GST-000232       GS  Система персонализации игрового процесса     False     570            Dota 2 B_EXTENDED             T1    0.847983    570_B_EXTENDED_0225    15
GST-000185       GS                       Система перемещения     False     570            Dota 2 B_EXTENDED             T1    0.847797    570_B_EXTENDED_0225    16
GST-000194       GS            Система командной деятельности     False     570            Dota 2 B_EXTENDED             T1    0.847288    570_B_EXTENDED_0225    17
GST-000243       GS                  Система боевых пропусков     False     570            Dota 2 B_EXTENDED             T1    0.847066    570_B_EXTENDED_0225    18
GST-001179       GI              Многостороннее соперничество     False     570            Dota 2 B_EXTENDED             T1    0.847023    570_B_EXTENDED_0225    19
GST-000488       DP        Масштабируемость игрового процесса     False     570            Dota 2 B_EXTENDED             T1    0.846242    570_B_EXTENDED_0225    20
GST-000205       GS                Система подбора участников     False     570            Dota 2 B_EXTENDED             T2    0.853487    570_B_EXTENDED_0225     1
GST-000421       DP                      Баланс игровых ролей     False     570            Dota 2 B_EXTENDED             T2    0.848952    570_B_EXTENDED_0090     2
GST-000223       GS                   Система обучения игрока     False     570            Dota 2 B_EXTENDED             T2    0.846608    570_B_EXTENDED_0225     3
GST-000207       GS                Система баланса участников     False     570            Dota 2 B_EXTENDED             T2    0.841512    570_B_EXTENDED_0090     4
GST-000204       GS                         Турнирная система     False     570            Dota 2 B_EXTENDED             T2    0.840749    570_B_EXTENDED_0225     5
GST-000145       GS            Система навыков и способностей     False     570            Dota 2 B_EXTENDED             T2    0.839783    570_B_EXTENDED_0225     6
GST-000215       GS                    Система игровых знаний     False     570            Dota 2 B_EXTENDED             T2    0.838942    570_B_EXTENDED_0225     7
GST-000487       DP               Устойчивость игровых систем     False     570            Dota 2 B_EXTENDED             T2    0.837533    570_B_EXTENDED_0225     8
GST-000152       GS                        Система достижений     False     570            Dota 2 B_EXTENDED             T2    0.834094    570_B_EXTENDED_0225     9
GST-000394       DP                Баланс сложности и навыков     False     570            Dota 2 B_EXTENDED             T2    0.833984    570_B_EXTENDED_0090    10
GST-000202       GS                      Система соревнований     False     570            Dota 2 B_EXTENDED             T2    0.832639    570_B_EXTENDED_0225    11
GST-000233       GS                    Система управления NPC     False     570            Dota 2 B_EXTENDED             T2    0.832044    570_B_EXTENDED_0225    12
GST-000201       GS                            Боевая система      True     570            Dota 2 B_EXTENDED             T2    0.831932    570_B_EXTENDED_0225    13
GST-000828       TS                      Моделирование игрока     False     570            Dota 2 B_EXTENDED             T2    0.830217    570_B_EXTENDED_0225    14
GST-000238       GS          Рекомендательная игровая система     False     570            Dota 2 B_EXTENDED             T2    0.829727    570_B_EXTENDED_0225    15
GST-000049       GE                                     Навык     False     570            Dota 2 B_EXTENDED             T2    0.829677    570_B_EXTENDED_0225    16
GST-000178       GS                        Система экипировки      True     570            Dota 2 B_EXTENDED             T2    0.829499    570_B_EXTENDED_0225    17
GST-000232       GS  Система персонализации игрового процесса     False     570            Dota 2 B_EXTENDED             T2    0.828769    570_B_EXTENDED_0225    18
GST-001062       GM                         Подбор соперников     False     570            Dota 2 B_EXTENDED             T2    0.827397    570_B_EXTENDED_0225    19
GST-000851       TS              Алгоритмы подбора участников     False     570            Dota 2 B_EXTENDED             T2    0.826886    570_B_EXTENDED_0180    20
GST-000205       GS                Система подбора участников     False     570            Dota 2 B_EXTENDED             T3    0.863981    570_B_EXTENDED_0225     1
GST-000421       DP                      Баланс игровых ролей     False     570            Dota 2 B_EXTENDED             T3    0.852407    570_B_EXTENDED_0090     2
GST-000215       GS                    Система игровых знаний     False     570            Dota 2 B_EXTENDED             T3    0.845522    570_B_EXTENDED_0225     3
GST-000223       GS                   Система обучения игрока     False     570            Dota 2 B_EXTENDED             T3    0.842411    570_B_EXTENDED_0225     4
GST-000877       TS                   Поведенческая аналитика     False     570            Dota 2 B_EXTENDED             T3    0.842112    570_B_EXTENDED_0225     5
GST-000228       GS       Система сохранения и восстановления     False     570            Dota 2 B_EXTENDED             T3    0.841710    570_B_EXTENDED_0225     6
GST-000947       GM              Комплексная проверка навыков     False     570            Dota 2 B_EXTENDED             T3    0.839663    570_B_EXTENDED_0225     7
GST-000207       GS                Система баланса участников     False     570            Dota 2 B_EXTENDED             T3    0.838188    570_B_EXTENDED_0090     8
GST-000851       TS              Алгоритмы подбора участников     False     570            Dota 2 B_EXTENDED             T3    0.838111    570_B_EXTENDED_0180     9
GST-000145       GS            Система навыков и способностей     False     570            Dota 2 B_EXTENDED             T3    0.835740    570_B_EXTENDED_0225    10
GST-000150       GS                             Система целей     False     570            Dota 2 B_EXTENDED             T3    0.835546    570_B_EXTENDED_0225    11
GST-000850       TS           Межплатформенное взаимодействие     False     570            Dota 2 B_EXTENDED             T3    0.834165    570_B_EXTENDED_0225    12
GST-000201       GS                            Боевая система      True     570            Dota 2 B_EXTENDED             T3    0.833762    570_B_EXTENDED_0225    13
GST-000232       GS  Система персонализации игрового процесса     False     570            Dota 2 B_EXTENDED             T3    0.833608    570_B_EXTENDED_0225    14
GST-000299       DY                   Конкурентное равновесие     False     570            Dota 2 B_EXTENDED             T3    0.833561    570_B_EXTENDED_0090    15
GST-000202       GS                      Система соревнований     False     570            Dota 2 B_EXTENDED             T3    0.831970    570_B_EXTENDED_0225    16
GST-000383       DP                   Контроль над действиями     False     570            Dota 2 B_EXTENDED             T3    0.831558    570_B_EXTENDED_0225    17
GST-000394       DP                Баланс сложности и навыков     False     570            Dota 2 B_EXTENDED             T3    0.831351    570_B_EXTENDED_0090    18
GST-000396       DP              Доступность начального этапа     False     570            Dota 2 B_EXTENDED             T3    0.831148    570_B_EXTENDED_0180    19
GST-000488       DP        Масштабируемость игрового процесса     False     570            Dota 2 B_EXTENDED             T3    0.830772    570_B_EXTENDED_0225    20
GST-000324       DY                   Доминирование стратегии     False  394360 Hearts of Iron IV    A_SHORT             T1    0.846634    394360_A_SHORT_0000     1
GST-001153       GI            Индивидуальный выбор стратегии     False  394360 Hearts of Iron IV    A_SHORT             T1    0.840750    394360_A_SHORT_0000     2
GST-001183       GI             Стратегическое противостояние     False  394360 Hearts of Iron IV    A_SHORT             T1    0.840247    394360_A_SHORT_0000     3
GST-000420       DP                          Баланс стратегий     False  394360 Hearts of Iron IV    A_SHORT             T1    0.838467    394360_A_SHORT_0000     4
GST-000951       GM                      Стратегический выбор     False  394360 Hearts of Iron IV    A_SHORT             T1    0.836863    394360_A_SHORT_0000     5
GST-000331       DY               Стратегическая конвергенция     False  394360 Hearts of Iron IV    A_SHORT             T1    0.834185    394360_A_SHORT_0000     6
GST-001194       GI        Стратегическое сокрытие информации     False  394360 Hearts of Iron IV    A_SHORT             T1    0.833451    394360_A_SHORT_0000     7
GST-001244       GI        Экспериментирование со стратегиями     False  394360 Hearts of Iron IV    A_SHORT             T1    0.833217    394360_A_SHORT_0000     8
GST-000222       GS                Система карточных сражений     False  394360 Hearts of Iron IV    A_SHORT             T1    0.832352    394360_A_SHORT_0000     9
GST-000322       DY             Возникновение новых стратегий     False  394360 Hearts of Iron IV    A_SHORT             T1    0.832092    394360_A_SHORT_0000    10
GST-000382       DP                   Вариативность стратегий     False  394360 Hearts of Iron IV    A_SHORT             T1    0.830285    394360_A_SHORT_0000    11
GST-001147       GI               Стратегическое планирование      True  394360 Hearts of Iron IV    A_SHORT             T1    0.829894    394360_A_SHORT_0000    12
GST-000327       DY             Стратегическая диверсификация     False  394360 Hearts of Iron IV    A_SHORT             T1    0.827569    394360_A_SHORT_0000    13
GST-000373       DP                       Иерархичность целей     False  394360 Hearts of Iron IV    A_SHORT             T1    0.826838    394360_A_SHORT_0000    14
GST-001285       GD                            Иерархия целей     False  394360 Hearts of Iron IV    A_SHORT             T1    0.826838    394360_A_SHORT_0000    15
GST-001381       GD        Комбинационная карточная стратегия     False  394360 Hearts of Iron IV    A_SHORT             T1    0.825275    394360_A_SHORT_0000    16
GST-000326       DY              Стратегическая специализация     False  394360 Hearts of Iron IV    A_SHORT             T1    0.824835    394360_A_SHORT_0000    17
GST-001127       GM                   Изменение игровой среды     False  394360 Hearts of Iron IV    A_SHORT             T1    0.822337    394360_A_SHORT_0000    18
GST-000201       GS                            Боевая система      True  394360 Hearts of Iron IV    A_SHORT             T1    0.821601    394360_A_SHORT_0000    19
GST-000323       DY                 Распространение стратегий     False  394360 Hearts of Iron IV    A_SHORT             T1    0.821206    394360_A_SHORT_0000    20
GST-001183       GI             Стратегическое противостояние     False  394360 Hearts of Iron IV    A_SHORT             T2    0.811965    394360_A_SHORT_0000     1
GST-000420       DP                          Баланс стратегий     False  394360 Hearts of Iron IV    A_SHORT             T2    0.808977    394360_A_SHORT_0000     2
GST-000296       DY               Концентрация игровой власти     False  394360 Hearts of Iron IV    A_SHORT             T2    0.805832    394360_A_SHORT_0000     3
GST-000951       GM                      Стратегический выбор     False  394360 Hearts of Iron IV    A_SHORT             T2    0.804884    394360_A_SHORT_0000     4
GST-000324       DY                   Доминирование стратегии     False  394360 Hearts of Iron IV    A_SHORT             T2    0.801763    394360_A_SHORT_0000     5
GST-000331       DY               Стратегическая конвергенция     False  394360 Hearts of Iron IV    A_SHORT             T2    0.800194    394360_A_SHORT_0000     6
GST-000222       GS                Система карточных сражений     False  394360 Hearts of Iron IV    A_SHORT             T2    0.799300    394360_A_SHORT_0000     7
GST-000201       GS                            Боевая система      True  394360 Hearts of Iron IV    A_SHORT             T2    0.798100    394360_A_SHORT_0000     8
GST-000326       DY              Стратегическая специализация     False  394360 Hearts of Iron IV    A_SHORT             T2    0.797771    394360_A_SHORT_0000     9
GST-001190       GI                                 Убеждение     False  394360 Hearts of Iron IV    A_SHORT             T2    0.797301    394360_A_SHORT_0000    10
GST-001342       GD                               Высшая цель     False  394360 Hearts of Iron IV    A_SHORT             T2    0.797298    394360_A_SHORT_0000    11
GST-001147       GI               Стратегическое планирование      True  394360 Hearts of Iron IV    A_SHORT             T2    0.797231    394360_A_SHORT_0000    12
GST-001153       GI            Индивидуальный выбор стратегии     False  394360 Hearts of Iron IV    A_SHORT             T2    0.797020    394360_A_SHORT_0000    13
GST-000382       DP                   Вариативность стратегий     False  394360 Hearts of Iron IV    A_SHORT             T2    0.796896    394360_A_SHORT_0000    14
GST-001037       GM                            Сокрытие карты     False  394360 Hearts of Iron IV    A_SHORT             T2    0.794559    394360_A_SHORT_0000    15
GST-001284       GD                 Коллективная великая цель     False  394360 Hearts of Iron IV    A_SHORT             T2    0.793851    394360_A_SHORT_0000    16
GST-000290       DY                          Гонка вооружений     False  394360 Hearts of Iron IV    A_SHORT             T2    0.793379    394360_A_SHORT_0000    17
GST-000087       GE                             Игровая карта     False  394360 Hearts of Iron IV    A_SHORT             T2    0.792665    394360_A_SHORT_0000    18
GST-001127       GM                   Изменение игровой среды     False  394360 Hearts of Iron IV    A_SHORT             T2    0.792571    394360_A_SHORT_0000    19
GST-001194       GI        Стратегическое сокрытие информации     False  394360 Hearts of Iron IV    A_SHORT             T2    0.791419    394360_A_SHORT_0000    20
GST-000296       DY               Концентрация игровой власти     False  394360 Hearts of Iron IV    A_SHORT             T3    0.818099    394360_A_SHORT_0000     1
GST-001183       GI             Стратегическое противостояние     False  394360 Hearts of Iron IV    A_SHORT             T3    0.811130    394360_A_SHORT_0000     2
GST-000298       DY                    Обострение конкуренции     False  394360 Hearts of Iron IV    A_SHORT             T3    0.801509    394360_A_SHORT_0000     3
GST-001339       GD                        Нарративная миссия     False  394360 Hearts of Iron IV    A_SHORT             T3    0.799425    394360_A_SHORT_0000     4
GST-000382       DP                   Вариативность стратегий     False  394360 Hearts of Iron IV    A_SHORT             T3    0.798921    394360_A_SHORT_0000     5
GST-001127       GM                   Изменение игровой среды     False  394360 Hearts of Iron IV    A_SHORT             T3    0.797749    394360_A_SHORT_0000     6
GST-000324       DY                   Доминирование стратегии     False  394360 Hearts of Iron IV    A_SHORT             T3    0.797168    394360_A_SHORT_0000     7
GST-000201       GS                            Боевая система      True  394360 Hearts of Iron IV    A_SHORT             T3    0.797099    394360_A_SHORT_0000     8
GST-000290       DY                          Гонка вооружений     False  394360 Hearts of Iron IV    A_SHORT             T3    0.796918    394360_A_SHORT_0000     9
GST-000951       GM                      Стратегический выбор     False  394360 Hearts of Iron IV    A_SHORT             T3    0.794088    394360_A_SHORT_0000    10
GST-001284       GD                 Коллективная великая цель     False  394360 Hearts of Iron IV    A_SHORT             T3    0.793557    394360_A_SHORT_0000    11
GST-000295       DY                     Закрепление лидерства     False  394360 Hearts of Iron IV    A_SHORT             T3    0.793122    394360_A_SHORT_0000    12
GST-000453       DP          Последовательность игрового мира     False  394360 Hearts of Iron IV    A_SHORT             T3    0.792505    394360_A_SHORT_0000    13
GST-000331       DY               Стратегическая конвергенция     False  394360 Hearts of Iron IV    A_SHORT             T3    0.792386    394360_A_SHORT_0000    14
GST-001154       GI                 Анализ игрового состояния     False  394360 Hearts of Iron IV    A_SHORT             T3    0.791968    394360_A_SHORT_0000    15
GST-000222       GS                Система карточных сражений     False  394360 Hearts of Iron IV    A_SHORT             T3    0.791907    394360_A_SHORT_0000    16
GST-000238       GS          Рекомендательная игровая система     False  394360 Hearts of Iron IV    A_SHORT             T3    0.791896    394360_A_SHORT_0000    17
GST-000330       DY                Стратегическая цикличность     False  394360 Hearts of Iron IV    A_SHORT             T3    0.790245    394360_A_SHORT_0000    18
GST-000299       DY                   Конкурентное равновесие     False  394360 Hearts of Iron IV    A_SHORT             T3    0.788375    394360_A_SHORT_0000    19
GST-000326       DY              Стратегическая специализация     False  394360 Hearts of Iron IV    A_SHORT             T3    0.788322    394360_A_SHORT_0000    20
GST-000332       DY                 Территориальная экспансия     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.840788 394360_B_EXTENDED_0180     1
GST-000324       DY                   Доминирование стратегии     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.836782 394360_B_EXTENDED_0000     2
GST-001153       GI            Индивидуальный выбор стратегии     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.834714 394360_B_EXTENDED_0000     3
GST-000199       GS                        Система дипломатии     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.832623 394360_B_EXTENDED_0045     4
GST-001183       GI             Стратегическое противостояние     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.831069 394360_B_EXTENDED_0000     5
GST-001244       GI        Экспериментирование со стратегиями     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.826044 394360_B_EXTENDED_0000     6
GST-001044       GM                       Разрушение объектов     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.825510 394360_B_EXTENDED_0135     7
GST-000951       GM                      Стратегический выбор     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.825376 394360_B_EXTENDED_0000     8
GST-001147       GI               Стратегическое планирование      True  394360 Hearts of Iron IV B_EXTENDED             T1    0.824794 394360_B_EXTENDED_0090     9
GST-000326       DY              Стратегическая специализация     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.824050 394360_B_EXTENDED_0000    10
GST-001287       GD                Альтернативные пути к цели     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.822725 394360_B_EXTENDED_0180    11
GST-001194       GI        Стратегическое сокрытие информации     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.822198 394360_B_EXTENDED_0000    12
GST-000420       DP                          Баланс стратегий     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.820762 394360_B_EXTENDED_0000    13
GST-001281       GD               Основные и побочные задания     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.819831 394360_B_EXTENDED_0180    14
GST-001338       GD                                Экспедиция     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.819623 394360_B_EXTENDED_0180    15
GST-000327       DY             Стратегическая диверсификация     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.819379 394360_B_EXTENDED_0000    16
GST-000323       DY                 Распространение стратегий     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.819001 394360_B_EXTENDED_0000    17
GST-000023       GE                            Игровой ресурс      True  394360 Hearts of Iron IV B_EXTENDED             T1    0.818009 394360_B_EXTENDED_0135    18
GST-000331       DY               Стратегическая конвергенция     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.817634 394360_B_EXTENDED_0000    19
GST-000322       DY             Возникновение новых стратегий     False  394360 Hearts of Iron IV B_EXTENDED             T1    0.814845 394360_B_EXTENDED_0000    20
GST-000296       DY               Концентрация игровой власти     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.820866 394360_B_EXTENDED_0135     1
GST-001183       GI             Стратегическое противостояние     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.820384 394360_B_EXTENDED_0045     2
GST-001044       GM                       Разрушение объектов     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.819506 394360_B_EXTENDED_0135     3
GST-000199       GS                        Система дипломатии     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.819440 394360_B_EXTENDED_0045     4
GST-001147       GI               Стратегическое планирование      True  394360 Hearts of Iron IV B_EXTENDED             T2    0.818359 394360_B_EXTENDED_0090     5
GST-000420       DP                          Баланс стратегий     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.814508 394360_B_EXTENDED_0045     6
GST-000324       DY                   Доминирование стратегии     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.812797 394360_B_EXTENDED_0090     7
GST-001037       GM                            Сокрытие карты     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.812189 394360_B_EXTENDED_0135     8
GST-000332       DY                 Территориальная экспансия     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.810807 394360_B_EXTENDED_0180     9
GST-000239       GS             Система внутриигровых покупок     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.809753 394360_B_EXTENDED_0135    10
GST-000292       DY                     Деэскалация конфликта     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.809371 394360_B_EXTENDED_0045    11
GST-001372       GD              Экономическое противостояние     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.808721 394360_B_EXTENDED_0045    12
GST-001153       GI            Индивидуальный выбор стратегии     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.807818 394360_B_EXTENDED_0045    13
GST-001374       GD            Баланс альтернативных ресурсов     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.805370 394360_B_EXTENDED_0045    14
GST-000951       GM                      Стратегический выбор     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.803885 394360_B_EXTENDED_0045    15
GST-001381       GD        Комбинационная карточная стратегия     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.803057 394360_B_EXTENDED_0045    16
GST-001187       GI                                Обсуждение     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.802408 394360_B_EXTENDED_0135    17
GST-000323       DY                 Распространение стратегий     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.802144 394360_B_EXTENDED_0090    18
GST-001281       GD               Основные и побочные задания     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.801692 394360_B_EXTENDED_0180    19
GST-000351       DY             Отказ от игровой деятельности     False  394360 Hearts of Iron IV B_EXTENDED             T2    0.801044 394360_B_EXTENDED_0135    20
GST-001183       GI             Стратегическое противостояние     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.832752 394360_B_EXTENDED_0045     1
GST-000296       DY               Концентрация игровой власти     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.822424 394360_B_EXTENDED_0135     2
GST-000292       DY                     Деэскалация конфликта     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.815362 394360_B_EXTENDED_0045     3
GST-000330       DY                Стратегическая цикличность     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.814665 394360_B_EXTENDED_0045     4
GST-000199       GS                        Система дипломатии     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.814342 394360_B_EXTENDED_0045     5
GST-001044       GM                       Разрушение объектов     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.813153 394360_B_EXTENDED_0135     6
GST-000338       DY                          Деградация среды     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.812955 394360_B_EXTENDED_0135     7
GST-001147       GI               Стратегическое планирование      True  394360 Hearts of Iron IV B_EXTENDED             T3    0.812269 394360_B_EXTENDED_0090     8
GST-000324       DY                   Доминирование стратегии     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.811929 394360_B_EXTENDED_0045     9
GST-000327       DY             Стратегическая диверсификация     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.811523 394360_B_EXTENDED_0090    10
GST-000239       GS             Система внутриигровых покупок     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.811211 394360_B_EXTENDED_0135    11
GST-001372       GD              Экономическое противостояние     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.811177 394360_B_EXTENDED_0045    12
GST-001195       GI                              Обман и блеф     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.808981 394360_B_EXTENDED_0135    13
GST-000374       DP                     Согласованность целей     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.807918 394360_B_EXTENDED_0045    14
GST-001339       GD                        Нарративная миссия     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.807677 394360_B_EXTENDED_0045    15
GST-000959       GM                      Выбор с компромиссом     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.806948 394360_B_EXTENDED_0045    16
GST-001350       GD                Динамическое повествование     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.805280 394360_B_EXTENDED_0135    17
GST-000382       DP                   Вариативность стратегий     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.805208 394360_B_EXTENDED_0090    18
GST-000420       DP                          Баланс стратегий     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.804635 394360_B_EXTENDED_0045    19
GST-000291       DY                       Эскалация конфликта     False  394360 Hearts of Iron IV B_EXTENDED             T3    0.804433 394360_B_EXTENDED_0045    20
GST-000985       GM                              Наследование     False  413150    Stardew Valley    A_SHORT             T1    0.858840    413150_A_SHORT_0000     1
GST-000184       GS                      Система наследования     False  413150    Stardew Valley    A_SHORT             T1    0.847786    413150_A_SHORT_0000     2
GST-001320       GD                                   Фарминг     False  413150    Stardew Valley    A_SHORT             T1    0.847727    413150_A_SHORT_0000     3
GST-001360       GD                 Наследственная прогрессия     False  413150    Stardew Valley    A_SHORT             T1    0.842789    413150_A_SHORT_0000     4
GST-000268       DY                    Перераспределение благ     False  413150    Stardew Valley    A_SHORT             T1    0.828132    413150_A_SHORT_0000     5
GST-000992       GM                           Конструирование     False  413150    Stardew Valley    A_SHORT             T1    0.827112    413150_A_SHORT_0000     6
GST-000684       PE                           Эффект владения     False  413150    Stardew Valley    A_SHORT             T1    0.825970    413150_A_SHORT_0000     7
GST-001011       GM                            Инвестирование      True  413150    Stardew Valley    A_SHORT             T1    0.824388    413150_A_SHORT_0000     8
GST-001355       GD             Персональный изменяющийся мир     False  413150    Stardew Valley    A_SHORT             T1    0.824223    413150_A_SHORT_0000     9
GST-000757       PE                    Когнитивная перегрузка     False  413150    Stardew Valley    A_SHORT             T1    0.823983    413150_A_SHORT_0000    10
GST-000670       PE         Удовольствие от игрового процесса     False  413150    Stardew Valley    A_SHORT             T1    0.823798    413150_A_SHORT_0000    11
GST-001422       GD                    Генеративные испытания     False  413150    Stardew Valley    A_SHORT             T1    0.823766    413150_A_SHORT_0000    12
GST-000288       DY       Накопление производственных запасов     False  413150    Stardew Valley    A_SHORT             T1    0.822780    413150_A_SHORT_0000    13
GST-000761       PE                   Выученная беспомощность     False  413150    Stardew Valley    A_SHORT             T1    0.822623    413150_A_SHORT_0000    14
GST-001318       GD                 Генеративное сотворчество     False  413150    Stardew Valley    A_SHORT             T1    0.822023    413150_A_SHORT_0000    15
GST-000659       PE                          Эффект генерации     False  413150    Stardew Valley    A_SHORT             T1    0.821401    413150_A_SHORT_0000    16
GST-000826       TS Генеративное создание трёхмерных объектов     False  413150    Stardew Valley    A_SHORT             T1    0.820834    413150_A_SHORT_0000    17
GST-000179       GS                Система создания предметов      True  413150    Stardew Valley    A_SHORT             T1    0.819594    413150_A_SHORT_0000    18
GST-001351       GD                 Развитие собственной базы     False  413150    Stardew Valley    A_SHORT             T1    0.819271    413150_A_SHORT_0000    19
GST-001148       GI                       Экспериментирование     False  413150    Stardew Valley    A_SHORT             T1    0.819203    413150_A_SHORT_0000    20
GST-001320       GD                                   Фарминг     False  413150    Stardew Valley    A_SHORT             T2    0.819363    413150_A_SHORT_0000     1
GST-000985       GM                              Наследование     False  413150    Stardew Valley    A_SHORT             T2    0.814017    413150_A_SHORT_0000     2
GST-000184       GS                      Система наследования     False  413150    Stardew Valley    A_SHORT             T2    0.805718    413150_A_SHORT_0000     3
GST-000775       TS              Генерация с начальным зерном     False  413150    Stardew Valley    A_SHORT             T2    0.804462    413150_A_SHORT_0000     4
GST-001351       GD                 Развитие собственной базы     False  413150    Stardew Valley    A_SHORT             T2    0.802531    413150_A_SHORT_0000     5
GST-001043       GM                             Строительство     False  413150    Stardew Valley    A_SHORT             T2    0.798584    413150_A_SHORT_0000     6
GST-000020       GE                                 Инвентарь     False  413150    Stardew Valley    A_SHORT             T2    0.796744    413150_A_SHORT_0000     7
GST-001319       GD                                     Гринд     False  413150    Stardew Valley    A_SHORT             T2    0.796260    413150_A_SHORT_0000     8
GST-001199       GI                                   Дарение     False  413150    Stardew Valley    A_SHORT             T2    0.795378    413150_A_SHORT_0000     9
GST-001098       GM                           Потеря ресурсов     False  413150    Stardew Valley    A_SHORT             T2    0.794326    413150_A_SHORT_0000    10
GST-000684       PE                           Эффект владения     False  413150    Stardew Valley    A_SHORT             T2    0.794200    413150_A_SHORT_0000    11
GST-000744       PE                         Ощущение наследия     False  413150    Stardew Valley    A_SHORT             T2    0.793655    413150_A_SHORT_0000    12
GST-001269       GD                            Дерево навыков     False  413150    Stardew Valley    A_SHORT             T2    0.793052    413150_A_SHORT_0000    13
GST-000014       GE                                Инструмент     False  413150    Stardew Valley    A_SHORT             T2    0.792998    413150_A_SHORT_0000    14
GST-001025       GM                            Драфт карточек     False  413150    Stardew Valley    A_SHORT             T2    0.792546    413150_A_SHORT_0000    15
GST-000543       PT            Подчёркивание личного владения     False  413150    Stardew Valley    A_SHORT             T2    0.791952    413150_A_SHORT_0000    16
GST-001127       GM                   Изменение игровой среды     False  413150    Stardew Valley    A_SHORT             T2    0.791575    413150_A_SHORT_0000    17
GST-000656       PE                            Перенос навыка     False  413150    Stardew Valley    A_SHORT             T2    0.791431    413150_A_SHORT_0000    18
GST-000088       GE                                Территория     False  413150    Stardew Valley    A_SHORT             T2    0.790838    413150_A_SHORT_0000    19
GST-001360       GD                 Наследственная прогрессия     False  413150    Stardew Valley    A_SHORT             T2    0.790627    413150_A_SHORT_0000    20
GST-000985       GM                              Наследование     False  413150    Stardew Valley    A_SHORT             T3    0.813160    413150_A_SHORT_0000     1
GST-001360       GD                 Наследственная прогрессия     False  413150    Stardew Valley    A_SHORT             T3    0.808807    413150_A_SHORT_0000     2
GST-000744       PE                         Ощущение наследия     False  413150    Stardew Valley    A_SHORT             T3    0.806216    413150_A_SHORT_0000     3
GST-001043       GM                             Строительство     False  413150    Stardew Valley    A_SHORT             T3    0.805946    413150_A_SHORT_0000     4
GST-000184       GS                      Система наследования     False  413150    Stardew Valley    A_SHORT             T3    0.805865    413150_A_SHORT_0000     5
GST-000640       PE                  Ориентация на мастерство     False  413150    Stardew Valley    A_SHORT             T3    0.804430    413150_A_SHORT_0000     6
GST-000544       PT     Вовлечение в самостоятельное создание     False  413150    Stardew Valley    A_SHORT             T3    0.803825    413150_A_SHORT_0000     7
GST-000364       DY                Эмерджентное повествование     False  413150    Stardew Valley    A_SHORT             T3    0.800558    413150_A_SHORT_0000     8
GST-001318       GD                 Генеративное сотворчество     False  413150    Stardew Valley    A_SHORT             T3    0.799179    413150_A_SHORT_0000     9
GST-001127       GM                   Изменение игровой среды     False  413150    Stardew Valley    A_SHORT             T3    0.798995    413150_A_SHORT_0000    10
GST-000761       PE                   Выученная беспомощность     False  413150    Stardew Valley    A_SHORT             T3    0.798810    413150_A_SHORT_0000    11
GST-000775       TS              Генерация с начальным зерном     False  413150    Stardew Valley    A_SHORT             T3    0.798232    413150_A_SHORT_0000    12
GST-000014       GE                                Инструмент     False  413150    Stardew Valley    A_SHORT             T3    0.797944    413150_A_SHORT_0000    13
GST-000338       DY                          Деградация среды     False  413150    Stardew Valley    A_SHORT             T3    0.797196    413150_A_SHORT_0000    14
GST-001351       GD                 Развитие собственной базы     False  413150    Stardew Valley    A_SHORT             T3    0.796773    413150_A_SHORT_0000    15
GST-001355       GD             Персональный изменяющийся мир     False  413150    Stardew Valley    A_SHORT             T3    0.796681    413150_A_SHORT_0000    16
GST-001350       GD                Динамическое повествование     False  413150    Stardew Valley    A_SHORT             T3    0.796341    413150_A_SHORT_0000    17
GST-000365       DY             Самоорганизация игровой среды     False  413150    Stardew Valley    A_SHORT             T3    0.795993    413150_A_SHORT_0000    18
GST-001098       GM                           Потеря ресурсов     False  413150    Stardew Valley    A_SHORT             T3    0.795601    413150_A_SHORT_0000    19
GST-000509       PT       Предоставление стартового прогресса     False  413150    Stardew Valley    A_SHORT             T3    0.794949    413150_A_SHORT_0000    20
GST-001320       GD                                   Фарминг     False  413150    Stardew Valley B_EXTENDED             T1    0.854239 413150_B_EXTENDED_0135     1
GST-001283       GD                          Сезонные задания     False  413150    Stardew Valley B_EXTENDED             T1    0.850756 413150_B_EXTENDED_0315     2
GST-001358       GD          Формирование комплекта персонажа     False  413150    Stardew Valley B_EXTENDED             T1    0.850534 413150_B_EXTENDED_0585     3
GST-000285       DY              Масштабирование производства     False  413150    Stardew Valley B_EXTENDED             T1    0.839286 413150_B_EXTENDED_0180     4
GST-001036       GM                   Исследование территории     False  413150    Stardew Valley B_EXTENDED             T1    0.836397 413150_B_EXTENDED_0315     5
GST-000949       GM                      Усложнение по этапам     False  413150    Stardew Valley B_EXTENDED             T1    0.835579 413150_B_EXTENDED_0180     6
GST-000011       GE                           Игровой предмет     False  413150    Stardew Valley B_EXTENDED             T1    0.835080 413150_B_EXTENDED_0585     7
GST-000442       DP                      Поддержка творчества     False  413150    Stardew Valley B_EXTENDED             T1    0.835059 413150_B_EXTENDED_0585     8
GST-000023       GE                            Игровой ресурс      True  413150    Stardew Valley B_EXTENDED             T1    0.834023 413150_B_EXTENDED_0585     9
GST-000978       GM                          Дарение предмета     False  413150    Stardew Valley B_EXTENDED             T1    0.833269 413150_B_EXTENDED_0540    10
GST-000179       GS                Система создания предметов      True  413150    Stardew Valley B_EXTENDED             T1    0.832916 413150_B_EXTENDED_0540    11
GST-000963       GM                          Улучшение навыка     False  413150    Stardew Valley B_EXTENDED             T1    0.831985 413150_B_EXTENDED_0180    12
GST-001314       GD           Перестраиваемый игровой процесс     False  413150    Stardew Valley B_EXTENDED             T1    0.831871 413150_B_EXTENDED_0585    13
GST-000992       GM                           Конструирование     False  413150    Stardew Valley B_EXTENDED             T1    0.831462 413150_B_EXTENDED_0540    14
GST-000470       DP                Настраиваемость управления     False  413150    Stardew Valley B_EXTENDED             T1    0.829578 413150_B_EXTENDED_0585    15
GST-000979       GM                        Улучшение предмета     False  413150    Stardew Valley B_EXTENDED             T1    0.829138 413150_B_EXTENDED_0540    16
GST-001346       GD               Постепенное раскрытие тайны     False  413150    Stardew Valley B_EXTENDED             T1    0.828831 413150_B_EXTENDED_0315    17
GST-000975       GM                    Использование предмета     False  413150    Stardew Valley B_EXTENDED             T1    0.828655 413150_B_EXTENDED_0585    18
GST-000846       TS                Выделенные игровые серверы     False  413150    Stardew Valley B_EXTENDED             T1    0.828612 413150_B_EXTENDED_0585    19
GST-000017       GE                       Наследуемый предмет     False  413150    Stardew Valley B_EXTENDED             T1    0.828380 413150_B_EXTENDED_0585    20
GST-001320       GD                                   Фарминг     False  413150    Stardew Valley B_EXTENDED             T2    0.843783 413150_B_EXTENDED_0135     1
GST-000179       GS                Система создания предметов      True  413150    Stardew Valley B_EXTENDED             T2    0.841658 413150_B_EXTENDED_0540     2
GST-000442       DP                      Поддержка творчества     False  413150    Stardew Valley B_EXTENDED             T2    0.821426 413150_B_EXTENDED_0585     3
GST-001283       GD                          Сезонные задания     False  413150    Stardew Valley B_EXTENDED             T2    0.818435 413150_B_EXTENDED_0315     4
GST-000992       GM                           Конструирование     False  413150    Stardew Valley B_EXTENDED             T2    0.816447 413150_B_EXTENDED_0540     5
GST-001332       GD                           Скрытые секреты     False  413150    Stardew Valley B_EXTENDED             T2    0.816267 413150_B_EXTENDED_0315     6
GST-000014       GE                                Инструмент     False  413150    Stardew Valley B_EXTENDED             T2    0.814843 413150_B_EXTENDED_0585     7
GST-000088       GE                                Территория     False  413150    Stardew Valley B_EXTENDED             T2    0.814663 413150_B_EXTENDED_0045     8
GST-000011       GE                           Игровой предмет     False  413150    Stardew Valley B_EXTENDED             T2    0.814416 413150_B_EXTENDED_0585     9
GST-000979       GM                        Улучшение предмета     False  413150    Stardew Valley B_EXTENDED             T2    0.812885 413150_B_EXTENDED_0540    10
GST-000180       GS               Система улучшения предметов     False  413150    Stardew Valley B_EXTENDED             T2    0.812527 413150_B_EXTENDED_0540    11
GST-001358       GD          Формирование комплекта персонажа     False  413150    Stardew Valley B_EXTENDED             T2    0.812302 413150_B_EXTENDED_0540    12
GST-000650       PE                          Ощущение новизны     False  413150    Stardew Valley B_EXTENDED             T2    0.811713 413150_B_EXTENDED_0270    13
GST-000986       GM                             Сбор ресурсов     False  413150    Stardew Valley B_EXTENDED             T2    0.811032 413150_B_EXTENDED_0135    14
GST-001230       GI              Поддержание дружеских связей     False  413150    Stardew Valley B_EXTENDED             T2    0.810706 413150_B_EXTENDED_0270    15
GST-000061       GE                                     Квест     False  413150    Stardew Valley B_EXTENDED             T2    0.810058 413150_B_EXTENDED_0315    16
GST-001127       GM                   Изменение игровой среды     False  413150    Stardew Valley B_EXTENDED             T2    0.809952 413150_B_EXTENDED_0045    17
GST-000034       GE                               Вместимость     False  413150    Stardew Valley B_EXTENDED             T2    0.809095 413150_B_EXTENDED_0585    18
GST-000963       GM                          Улучшение навыка     False  413150    Stardew Valley B_EXTENDED             T2    0.808748 413150_B_EXTENDED_0180    19
GST-000023       GE                            Игровой ресурс      True  413150    Stardew Valley B_EXTENDED             T2    0.808715 413150_B_EXTENDED_0585    20
GST-000179       GS                Система создания предметов      True  413150    Stardew Valley B_EXTENDED             T3    0.837594 413150_B_EXTENDED_0540     1
GST-001358       GD          Формирование комплекта персонажа     False  413150    Stardew Valley B_EXTENDED             T3    0.832977 413150_B_EXTENDED_0540     2
GST-001332       GD                           Скрытые секреты     False  413150    Stardew Valley B_EXTENDED             T3    0.827436 413150_B_EXTENDED_0315     3
GST-000544       PT     Вовлечение в самостоятельное создание     False  413150    Stardew Valley B_EXTENDED             T3    0.827127 413150_B_EXTENDED_0540     4
GST-000238       GS          Рекомендательная игровая система     False  413150    Stardew Valley B_EXTENDED             T3    0.825857 413150_B_EXTENDED_0540     5
GST-000442       DP                      Поддержка творчества     False  413150    Stardew Valley B_EXTENDED             T3    0.824111 413150_B_EXTENDED_0585     6
GST-000145       GS            Система навыков и способностей     False  413150    Stardew Valley B_EXTENDED             T3    0.823311 413150_B_EXTENDED_0540     7
GST-000095       GE                                    Здание     False  413150    Stardew Valley B_EXTENDED             T3    0.822568 413150_B_EXTENDED_0585     8
GST-001322       GD                   Цикл добычи и улучшения     False  413150    Stardew Valley B_EXTENDED             T3    0.822552 413150_B_EXTENDED_0540     9
GST-000365       DY             Самоорганизация игровой среды     False  413150    Stardew Valley B_EXTENDED             T3    0.822475 413150_B_EXTENDED_0045    10
GST-000975       GM                    Использование предмета     False  413150    Stardew Valley B_EXTENDED             T3    0.822105 413150_B_EXTENDED_0540    11
GST-000992       GM                           Конструирование     False  413150    Stardew Valley B_EXTENDED             T3    0.821808 413150_B_EXTENDED_0540    12
GST-001419       GD             Развивающиеся отношения с NPC     False  413150    Stardew Valley B_EXTENDED             T3    0.820566 413150_B_EXTENDED_0270    13
GST-000012       GE                                Снаряжение     False  413150    Stardew Valley B_EXTENDED             T3    0.820037 413150_B_EXTENDED_0540    14
GST-000338       DY                          Деградация среды     False  413150    Stardew Valley B_EXTENDED             T3    0.819453 413150_B_EXTENDED_0045    15
GST-000397       DP                          Глубина освоения     False  413150    Stardew Valley B_EXTENDED             T3    0.818735 413150_B_EXTENDED_0540    16
GST-000285       DY              Масштабирование производства     False  413150    Stardew Valley B_EXTENDED             T3    0.818707 413150_B_EXTENDED_0180    17
GST-000794       TS           Процедурная генерация предметов     False  413150    Stardew Valley B_EXTENDED             T3    0.818524 413150_B_EXTENDED_0540    18
GST-000100       GE                             Список друзей     False  413150    Stardew Valley B_EXTENDED             T3    0.818227 413150_B_EXTENDED_0270    19
GST-000949       GM                      Усложнение по этапам     False  413150    Stardew Valley B_EXTENDED             T3    0.818010 413150_B_EXTENDED_0180    20
```

## 7. Кандидаты и текстовые свидетельства

```json
[
  {
    "game_name": "Dota 2",
    "rank": 1,
    "entity_id": "GST-000205",
    "name_ru": "Система подбора участников",
    "similarity": 0.8639808893203735,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 2,
    "entity_id": "GST-000421",
    "name_ru": "Баланс игровых ролей",
    "similarity": 0.8524073362350464,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0090",
    "text": "can fill multiple roles, and there's an abundance of items to help meet the needs of each game. Dota doesn't provide limitations on how to play, it empowers you to express your own style. All heroes are free. Competitive balance is Dota's crown jewel, and to ensure everyone is playing on an even field, the core content of the game—like"
  },
  {
    "game_name": "Dota 2",
    "rank": 3,
    "entity_id": "GST-000215",
    "name_ru": "Система игровых знаний",
    "similarity": 0.8455221652984619,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 4,
    "entity_id": "GST-000223",
    "name_ru": "Система обучения игрока",
    "similarity": 0.8424108624458313,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 5,
    "entity_id": "GST-000877",
    "name_ru": "Поведенческая аналитика",
    "similarity": 0.8421123027801514,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 6,
    "entity_id": "GST-000228",
    "name_ru": "Система сохранения и восстановления",
    "similarity": 0.841709554195404,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 7,
    "entity_id": "GST-000947",
    "name_ru": "Комплексная проверка навыков",
    "similarity": 0.839663028717041,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 8,
    "entity_id": "GST-000207",
    "name_ru": "Система баланса участников",
    "similarity": 0.8381876945495605,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0090",
    "text": "can fill multiple roles, and there's an abundance of items to help meet the needs of each game. Dota doesn't provide limitations on how to play, it empowers you to express your own style. All heroes are free. Competitive balance is Dota's crown jewel, and to ensure everyone is playing on an even field, the core content of the game—like"
  },
  {
    "game_name": "Dota 2",
    "rank": 9,
    "entity_id": "GST-000851",
    "name_ru": "Алгоритмы подбора участников",
    "similarity": 0.8381111025810242,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0180",
    "text": "already included before you join your first match. Bring your friends and party up. Dota is deep, and constantly evolving, but it's never too late to join. Learn the ropes playing co-op vs. bots. Sharpen your skills in the hero demo mode. Jump into the behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each"
  },
  {
    "game_name": "Dota 2",
    "rank": 10,
    "entity_id": "GST-000145",
    "name_ru": "Система навыков и способностей",
    "similarity": 0.8357400894165039,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 11,
    "entity_id": "GST-000150",
    "name_ru": "Система целей",
    "similarity": 0.8355463743209839,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 12,
    "entity_id": "GST-000850",
    "name_ru": "Межплатформенное взаимодействие",
    "similarity": 0.834165096282959,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 13,
    "entity_id": "GST-000201",
    "name_ru": "Боевая система",
    "similarity": 0.8337615728378296,
    "in_pilot": true,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 14,
    "entity_id": "GST-000232",
    "name_ru": "Система персонализации игрового процесса",
    "similarity": 0.83360755443573,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 15,
    "entity_id": "GST-000299",
    "name_ru": "Конкурентное равновесие",
    "similarity": 0.8335612416267395,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0090",
    "text": "can fill multiple roles, and there's an abundance of items to help meet the needs of each game. Dota doesn't provide limitations on how to play, it empowers you to express your own style. All heroes are free. Competitive balance is Dota's crown jewel, and to ensure everyone is playing on an even field, the core content of the game—like"
  },
  {
    "game_name": "Dota 2",
    "rank": 16,
    "entity_id": "GST-000202",
    "name_ru": "Система соревнований",
    "similarity": 0.83197021484375,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 17,
    "entity_id": "GST-000383",
    "name_ru": "Контроль над действиями",
    "similarity": 0.8315584659576416,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Dota 2",
    "rank": 18,
    "entity_id": "GST-000394",
    "name_ru": "Баланс сложности и навыков",
    "similarity": 0.8313512802124023,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0090",
    "text": "can fill multiple roles, and there's an abundance of items to help meet the needs of each game. Dota doesn't provide limitations on how to play, it empowers you to express your own style. All heroes are free. Competitive balance is Dota's crown jewel, and to ensure everyone is playing on an even field, the core content of the game—like"
  },
  {
    "game_name": "Dota 2",
    "rank": 19,
    "entity_id": "GST-000396",
    "name_ru": "Доступность начального этапа",
    "similarity": 0.8311481475830078,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0180",
    "text": "already included before you join your first match. Bring your friends and party up. Dota is deep, and constantly evolving, but it's never too late to join. Learn the ropes playing co-op vs. bots. Sharpen your skills in the hero demo mode. Jump into the behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each"
  },
  {
    "game_name": "Dota 2",
    "rank": 20,
    "entity_id": "GST-000488",
    "name_ru": "Масштабируемость игрового процесса",
    "similarity": 0.8307724595069885,
    "in_pilot": false,
    "best_chunk_id": "570_B_EXTENDED_0225",
    "text": "behavior- and skill-based matchmaking system that ensures you'll be matched with the right players each game."
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 1,
    "entity_id": "GST-001183",
    "name_ru": "Стратегическое противостояние",
    "similarity": 0.8327516317367554,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0045",
    "text": "diplomatic alliance that will effectively wage war on ideological opponents. Hearts of Iron IV is more than a historical simulation. Alternate historical paths open up with almost every decision you make, from small ones such as where to launch your attack to crack open Fortress Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 2,
    "entity_id": "GST-000296",
    "name_ru": "Концентрация игровой власти",
    "similarity": 0.8224236965179443,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0135",
    "text": "means of destruction, set out factory instructions and pursue political objectives. Almost no part of the war goes untouched as you guide a nation of your choice through humanity’s darkest hour. This purchase comes with the Hearts of Iron IV base game as well as four expansion packs: Death or Dishonor: focuses on eastern and central European middle powers Together"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 3,
    "entity_id": "GST-000292",
    "name_ru": "Деэскалация конфликта",
    "similarity": 0.8153616786003113,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0045",
    "text": "diplomatic alliance that will effectively wage war on ideological opponents. Hearts of Iron IV is more than a historical simulation. Alternate historical paths open up with almost every decision you make, from small ones such as where to launch your attack to crack open Fortress Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 4,
    "entity_id": "GST-000330",
    "name_ru": "Стратегическая цикличность",
    "similarity": 0.8146649599075317,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0045",
    "text": "diplomatic alliance that will effectively wage war on ideological opponents. Hearts of Iron IV is more than a historical simulation. Alternate historical paths open up with almost every decision you make, from small ones such as where to launch your attack to crack open Fortress Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 5,
    "entity_id": "GST-000199",
    "name_ru": "Система дипломатии",
    "similarity": 0.8143422603607178,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0045",
    "text": "diplomatic alliance that will effectively wage war on ideological opponents. Hearts of Iron IV is more than a historical simulation. Alternate historical paths open up with almost every decision you make, from small ones such as where to launch your attack to crack open Fortress Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 6,
    "entity_id": "GST-001044",
    "name_ru": "Разрушение объектов",
    "similarity": 0.813152551651001,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0135",
    "text": "means of destruction, set out factory instructions and pursue political objectives. Almost no part of the war goes untouched as you guide a nation of your choice through humanity’s darkest hour. This purchase comes with the Hearts of Iron IV base game as well as four expansion packs: Death or Dishonor: focuses on eastern and central European middle powers Together"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 7,
    "entity_id": "GST-000338",
    "name_ru": "Деградация среды",
    "similarity": 0.8129546046257019,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0135",
    "text": "means of destruction, set out factory instructions and pursue political objectives. Almost no part of the war goes untouched as you guide a nation of your choice through humanity’s darkest hour. This purchase comes with the Hearts of Iron IV base game as well as four expansion packs: Death or Dishonor: focuses on eastern and central European middle powers Together"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 8,
    "entity_id": "GST-001147",
    "name_ru": "Стратегическое планирование",
    "similarity": 0.8122693300247192,
    "in_pilot": true,
    "best_chunk_id": "394360_B_EXTENDED_0090",
    "text": "Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In Hearts of Iron IV , you can plan the military strategy almost down to the rivets, as you design division templates for your armies, research new modes of production and means of destruction, set out factory instructions and pursue political objectives. Almost no part of"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 9,
    "entity_id": "GST-000324",
    "name_ru": "Доминирование стратегии",
    "similarity": 0.8119285702705383,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0045",
    "text": "diplomatic alliance that will effectively wage war on ideological opponents. Hearts of Iron IV is more than a historical simulation. Alternate historical paths open up with almost every decision you make, from small ones such as where to launch your attack to crack open Fortress Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 10,
    "entity_id": "GST-000327",
    "name_ru": "Стратегическая диверсификация",
    "similarity": 0.8115226030349731,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0090",
    "text": "Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In Hearts of Iron IV , you can plan the military strategy almost down to the rivets, as you design division templates for your armies, research new modes of production and means of destruction, set out factory instructions and pursue political objectives. Almost no part of"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 11,
    "entity_id": "GST-000239",
    "name_ru": "Система внутриигровых покупок",
    "similarity": 0.8112109899520874,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0135",
    "text": "means of destruction, set out factory instructions and pursue political objectives. Almost no part of the war goes untouched as you guide a nation of your choice through humanity’s darkest hour. This purchase comes with the Hearts of Iron IV base game as well as four expansion packs: Death or Dishonor: focuses on eastern and central European middle powers Together"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 12,
    "entity_id": "GST-001372",
    "name_ru": "Экономическое противостояние",
    "similarity": 0.8111771941184998,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0045",
    "text": "diplomatic alliance that will effectively wage war on ideological opponents. Hearts of Iron IV is more than a historical simulation. Alternate historical paths open up with almost every decision you make, from small ones such as where to launch your attack to crack open Fortress Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 13,
    "entity_id": "GST-001195",
    "name_ru": "Обман и блеф",
    "similarity": 0.8089812397956848,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0135",
    "text": "means of destruction, set out factory instructions and pursue political objectives. Almost no part of the war goes untouched as you guide a nation of your choice through humanity’s darkest hour. This purchase comes with the Hearts of Iron IV base game as well as four expansion packs: Death or Dishonor: focuses on eastern and central European middle powers Together"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 14,
    "entity_id": "GST-000374",
    "name_ru": "Согласованность целей",
    "similarity": 0.8079178333282471,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0045",
    "text": "diplomatic alliance that will effectively wage war on ideological opponents. Hearts of Iron IV is more than a historical simulation. Alternate historical paths open up with almost every decision you make, from small ones such as where to launch your attack to crack open Fortress Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 15,
    "entity_id": "GST-001339",
    "name_ru": "Нарративная миссия",
    "similarity": 0.8076766729354858,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0045",
    "text": "diplomatic alliance that will effectively wage war on ideological opponents. Hearts of Iron IV is more than a historical simulation. Alternate historical paths open up with almost every decision you make, from small ones such as where to launch your attack to crack open Fortress Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 16,
    "entity_id": "GST-000959",
    "name_ru": "Выбор с компромиссом",
    "similarity": 0.8069483637809753,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0045",
    "text": "diplomatic alliance that will effectively wage war on ideological opponents. Hearts of Iron IV is more than a historical simulation. Alternate historical paths open up with almost every decision you make, from small ones such as where to launch your attack to crack open Fortress Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 17,
    "entity_id": "GST-001350",
    "name_ru": "Динамическое повествование",
    "similarity": 0.8052797317504883,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0135",
    "text": "means of destruction, set out factory instructions and pursue political objectives. Almost no part of the war goes untouched as you guide a nation of your choice through humanity’s darkest hour. This purchase comes with the Hearts of Iron IV base game as well as four expansion packs: Death or Dishonor: focuses on eastern and central European middle powers Together"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 18,
    "entity_id": "GST-000382",
    "name_ru": "Вариативность стратегий",
    "similarity": 0.8052079677581787,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0090",
    "text": "Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In Hearts of Iron IV , you can plan the military strategy almost down to the rivets, as you design division templates for your armies, research new modes of production and means of destruction, set out factory instructions and pursue political objectives. Almost no part of"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 19,
    "entity_id": "GST-000420",
    "name_ru": "Баланс стратегий",
    "similarity": 0.8046354651451111,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0045",
    "text": "diplomatic alliance that will effectively wage war on ideological opponents. Hearts of Iron IV is more than a historical simulation. Alternate historical paths open up with almost every decision you make, from small ones such as where to launch your attack to crack open Fortress Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In"
  },
  {
    "game_name": "Hearts of Iron IV",
    "rank": 20,
    "entity_id": "GST-000291",
    "name_ru": "Эскалация конфликта",
    "similarity": 0.8044331073760986,
    "in_pilot": false,
    "best_chunk_id": "394360_B_EXTENDED_0045",
    "text": "diplomatic alliance that will effectively wage war on ideological opponents. Hearts of Iron IV is more than a historical simulation. Alternate historical paths open up with almost every decision you make, from small ones such as where to launch your attack to crack open Fortress Europe, to large ones, such as whether to re-establish democracies or long forgotten monarchies. In"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 1,
    "entity_id": "GST-000179",
    "name_ru": "Система создания предметов",
    "similarity": 0.8375943303108215,
    "in_pilot": true,
    "best_chunk_id": "413150_B_EXTENDED_0540",
    "text": "have a wide variety of items to create. Some dishes you cook will even give you temporary boosts to skills, running speed, or combat prowess. Craft useful objects like scarecrows, oil makers, furnaces, or even the rare and expensive crystalarium. Customize the appearance of your character and house. With hundreds of decorative items to choose from, you'll have no trouble"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 2,
    "entity_id": "GST-001358",
    "name_ru": "Формирование комплекта персонажа",
    "similarity": 0.8329774141311646,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0540",
    "text": "have a wide variety of items to create. Some dishes you cook will even give you temporary boosts to skills, running speed, or combat prowess. Craft useful objects like scarecrows, oil makers, furnaces, or even the rare and expensive crystalarium. Customize the appearance of your character and house. With hundreds of decorative items to choose from, you'll have no trouble"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 3,
    "entity_id": "GST-001332",
    "name_ru": "Скрытые секреты",
    "similarity": 0.8274364471435547,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0315",
    "text": "you their secrets! Take part in seasonal festivals such as the luau, haunted maze, and feast of the winter star. Explore a vast, mysterious cave. As you travel deeper underground, you'll encounter new and dangerous monsters, powerful weapons, new environments, valuable gemstones, raw materials for crafting and upgrading tools, and mysteries to be uncovered. Breathe new life into the valley."
  },
  {
    "game_name": "Stardew Valley",
    "rank": 4,
    "entity_id": "GST-000544",
    "name_ru": "Вовлечение в самостоятельное создание",
    "similarity": 0.8271265029907227,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0540",
    "text": "have a wide variety of items to create. Some dishes you cook will even give you temporary boosts to skills, running speed, or combat prowess. Craft useful objects like scarecrows, oil makers, furnaces, or even the rare and expensive crystalarium. Customize the appearance of your character and house. With hundreds of decorative items to choose from, you'll have no trouble"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 5,
    "entity_id": "GST-000238",
    "name_ru": "Рекомендательная игровая система",
    "similarity": 0.8258569240570068,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0540",
    "text": "have a wide variety of items to create. Some dishes you cook will even give you temporary boosts to skills, running speed, or combat prowess. Craft useful objects like scarecrows, oil makers, furnaces, or even the rare and expensive crystalarium. Customize the appearance of your character and house. With hundreds of decorative items to choose from, you'll have no trouble"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 6,
    "entity_id": "GST-000442",
    "name_ru": "Поддержка творчества",
    "similarity": 0.8241109848022461,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0585",
    "text": "character and house. With hundreds of decorative items to choose from, you'll have no trouble creating the home of your dreams! Xbox controller support (with rumble)! (Keyboard still required for text input) Over two hours of original music."
  },
  {
    "game_name": "Stardew Valley",
    "rank": 7,
    "entity_id": "GST-000145",
    "name_ru": "Система навыков и способностей",
    "similarity": 0.8233112692832947,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0540",
    "text": "have a wide variety of items to create. Some dishes you cook will even give you temporary boosts to skills, running speed, or combat prowess. Craft useful objects like scarecrows, oil makers, furnaces, or even the rare and expensive crystalarium. Customize the appearance of your character and house. With hundreds of decorative items to choose from, you'll have no trouble"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 8,
    "entity_id": "GST-000095",
    "name_ru": "Здание",
    "similarity": 0.8225680589675903,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0585",
    "text": "character and house. With hundreds of decorative items to choose from, you'll have no trouble creating the home of your dreams! Xbox controller support (with rumble)! (Keyboard still required for text input) Over two hours of original music."
  },
  {
    "game_name": "Stardew Valley",
    "rank": 9,
    "entity_id": "GST-001322",
    "name_ru": "Цикл добычи и улучшения",
    "similarity": 0.8225517272949219,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0540",
    "text": "have a wide variety of items to create. Some dishes you cook will even give you temporary boosts to skills, running speed, or combat prowess. Craft useful objects like scarecrows, oil makers, furnaces, or even the rare and expensive crystalarium. Customize the appearance of your character and house. With hundreds of decorative items to choose from, you'll have no trouble"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 10,
    "entity_id": "GST-000365",
    "name_ru": "Самоорганизация игровой среды",
    "similarity": 0.8224749565124512,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0045",
    "text": "fields into a thriving home? It won't be easy. Ever since Joja Corporation came to town, the old ways of life have all but disappeared. The community center, once the town's most vibrant hub of activity, now lies in shambles. But the valley seems full of opportunity. With a little dedication, you might just be the one to restore Stardew"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 11,
    "entity_id": "GST-000975",
    "name_ru": "Использование предмета",
    "similarity": 0.8221045732498169,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0540",
    "text": "have a wide variety of items to create. Some dishes you cook will even give you temporary boosts to skills, running speed, or combat prowess. Craft useful objects like scarecrows, oil makers, furnaces, or even the rare and expensive crystalarium. Customize the appearance of your character and house. With hundreds of decorative items to choose from, you'll have no trouble"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 12,
    "entity_id": "GST-000992",
    "name_ru": "Конструирование",
    "similarity": 0.8218080997467041,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0540",
    "text": "have a wide variety of items to create. Some dishes you cook will even give you temporary boosts to skills, running speed, or combat prowess. Craft useful objects like scarecrows, oil makers, furnaces, or even the rare and expensive crystalarium. Customize the appearance of your character and house. With hundreds of decorative items to choose from, you'll have no trouble"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 13,
    "entity_id": "GST-001419",
    "name_ru": "Развивающиеся отношения с NPC",
    "similarity": 0.8205656409263611,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0270",
    "text": "finding new friends! Each person has their own daily schedule, birthday, unique mini-cutscenes, and new things to say throughout the week and year. As you make friends with them, they will open up to you, ask you for help with their personal troubles, or tell you their secrets! Take part in seasonal festivals such as the luau, haunted maze, and"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 14,
    "entity_id": "GST-000012",
    "name_ru": "Снаряжение",
    "similarity": 0.8200365304946899,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0540",
    "text": "have a wide variety of items to create. Some dishes you cook will even give you temporary boosts to skills, running speed, or combat prowess. Craft useful objects like scarecrows, oil makers, furnaces, or even the rare and expensive crystalarium. Customize the appearance of your character and house. With hundreds of decorative items to choose from, you'll have no trouble"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 15,
    "entity_id": "GST-000338",
    "name_ru": "Деградация среды",
    "similarity": 0.8194528818130493,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0045",
    "text": "fields into a thriving home? It won't be easy. Ever since Joja Corporation came to town, the old ways of life have all but disappeared. The community center, once the town's most vibrant hub of activity, now lies in shambles. But the valley seems full of opportunity. With a little dedication, you might just be the one to restore Stardew"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 16,
    "entity_id": "GST-000397",
    "name_ru": "Глубина освоения",
    "similarity": 0.8187348246574402,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0540",
    "text": "have a wide variety of items to create. Some dishes you cook will even give you temporary boosts to skills, running speed, or combat prowess. Craft useful objects like scarecrows, oil makers, furnaces, or even the rare and expensive crystalarium. Customize the appearance of your character and house. With hundreds of decorative items to choose from, you'll have no trouble"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 17,
    "entity_id": "GST-000285",
    "name_ru": "Масштабирование производства",
    "similarity": 0.8187074661254883,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0180",
    "text": "option to scale profit margin on produce sold for a more challenging experience. Improve your skills over time. As you make your way from a struggling greenhorn to a master farmer, you'll level up in 5 different areas: farming, mining, combat, fishing, and foraging. As you progress, you'll learn new cooking and crafting recipes, unlock new areas to explore, and"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 18,
    "entity_id": "GST-000794",
    "name_ru": "Процедурная генерация предметов",
    "similarity": 0.8185237050056458,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0540",
    "text": "have a wide variety of items to create. Some dishes you cook will even give you temporary boosts to skills, running speed, or combat prowess. Craft useful objects like scarecrows, oil makers, furnaces, or even the rare and expensive crystalarium. Customize the appearance of your character and house. With hundreds of decorative items to choose from, you'll have no trouble"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 19,
    "entity_id": "GST-000100",
    "name_ru": "Список друзей",
    "similarity": 0.8182272911071777,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0270",
    "text": "finding new friends! Each person has their own daily schedule, birthday, unique mini-cutscenes, and new things to say throughout the week and year. As you make friends with them, they will open up to you, ask you for help with their personal troubles, or tell you their secrets! Take part in seasonal festivals such as the luau, haunted maze, and"
  },
  {
    "game_name": "Stardew Valley",
    "rank": 20,
    "entity_id": "GST-000949",
    "name_ru": "Усложнение по этапам",
    "similarity": 0.8180103302001953,
    "in_pilot": false,
    "best_chunk_id": "413150_B_EXTENDED_0180",
    "text": "option to scale profit margin on produce sold for a more challenging experience. Improve your skills over time. As you make your way from a struggling greenhorn to a master farmer, you'll level up in 5 different areas: farming, mining, combat, fishing, and foraging. As you progress, you'll learn new cooking and crafting recipes, unlock new areas to explore, and"
  }
]
```

## 8. Инвентаризация файлов

```text
                     filename  size_bytes                                                           sha256
         retrieval_chunks.csv       14863 5102b4838d7292f430a325b858ac7d72f2884c5f4f7810604993042dd2f14647
        embedding_runtime.csv         142 f1f1f352a686ad423449e9e9f4e9b2b31c526beb4f77a4162d965d6dd49d89da
      semantic_candidates.csv     3846028 ec42fba3063982aa0017649e926493928d2cbac0b05d22166b446594518e741f
           semantic_top20.csv       53289 842dbd409ccc3d8c8e76cb20d5828491b4c498e37a8093deeaff33c60c378a94
     retrieval_comparison.csv        5144 b1e46153b59370d482e808b22fffc1de993b0970a40e6c390196318b1479eb98
semantic_evidence_preview.csv       29041 1f8628668cadf7fb46326f202d289011cb990beb749e5d9d11ad5873f49a45cd
       passage_embeddings.npy       43136 e8ee8888372eeb8270ce0d307c67db668d7a112ba8a4ab101d8120135f1769a1
                       T1.npy     2185856 374c7cce2c6562bd147eeaa92c42d0675bf8773c7d680c46b028eb7e75b0d5a5
                       T2.npy     2185856 41cbe52541a1d2fd8e9ea00f003d21f2920a849c8539f5239a9ae682b5cccd88
                       T3.npy     2185856 01763bef4a032a8e01079d369637f4aeea3fefb5c4eee6591a7181e112cdce9a
         semantic_config.json         351 9c44b85195c7ce7eebb6d0e67bd949a4f7e58b760627405ea464e22c47c205f3
```

## 9. Экономика исследования

```json
{
  "paid_llm_requests": 0,
  "additional_cost_rub": 0
}
```

## Выводы

- Сформированы мультиязычные векторные представления Taxonomy.
- Выполнен поиск по фрагментам игровых описаний.
- Проведено сравнение T1, T2 и T3.
- Сохранены наиболее релевантные фрагменты для каждого кандидата.

## Ограничения исследования

- Эталонная разметка отсутствует.
- Семантическая близость не является доказательством наличия сущности.
- Максимальное сходство может зависеть от количества фрагментов.
- Перекрывающиеся фрагменты зависимы.
- Сравнение TF-IDF и E5 также включает различие в способе фрагментации текста.
- Маркетинговые материалы ограничены по доказательной силе.

## Следующие шаги

- Содержательная оценка кандидатов.
- Выбор рабочей конфигурации поиска.
- Интеграция в Evidence Store.
- Формирование исследовательских утверждений GIP.
- Операциональная идентификация 20 калибровочных сущностей.
