# GameStudy — TF-IDF Baseline

Дата формирования: 2026-12-17T05:55:40.900222+00:00

## Цель исследования

Воспроизведение исторического эксперимента лексического поиска игровых сущностей для последующего сравнения с нейросетевым методом.

## Конфигурация TF-IDF

```json
{
  "analyzer": "word",
  "binary": false,
  "decode_error": "strict",
  "dtype": "<class 'numpy.float64'>",
  "encoding": "utf-8",
  "input": "content",
  "lowercase": true,
  "max_df": 1.0,
  "max_features": null,
  "min_df": 1,
  "ngram_range": [
    1,
    2
  ],
  "norm": "l2",
  "preprocessor": null,
  "smooth_idf": true,
  "stop_words": "english",
  "strip_accents": null,
  "sublinear_tf": true,
  "token_pattern": "(?u)\\b\\w\\w+\\b",
  "tokenizer": null,
  "use_idf": true,
  "vocabulary": null
}
```

## Размеры матриц

```json
{
  "vocabulary": 3386,
  "entity_matrix": [
    1423,
    3386
  ],
  "corpus_matrix": [
    6,
    3386
  ],
  "similarity_matrix": [
    6,
    1423
  ],
  "candidate_scores": 8538
}
```

## Результаты лексического поиска

```text
 app_id         game_name  corpus_id  entities  lexical_candidates  pilot_candidates  max_similarity  mean_similarity  candidate_pct
    570            Dota 2    A_SHORT      1423                  17                 1         0.12960          0.00079        1.19466
    570            Dota 2 B_EXTENDED      1423                 116                11         0.09688          0.00255        8.15179
 394360 Hearts of Iron IV    A_SHORT      1423                  56                 9         0.14951          0.00242        3.93535
 394360 Hearts of Iron IV B_EXTENDED      1423                 141                16         0.07324          0.00258        9.90864
 413150    Stardew Valley    A_SHORT      1423                  15                 1         0.13738          0.00086        1.05411
 413150    Stardew Valley B_EXTENDED      1423                 171                15         0.08571          0.00228       12.01687
```

## Top-20 кандидатов

```text
      app_id          game_name   corpus_id   entity_id class_id                                   name_ru                          name_en  in_pilot  similarity  rank
0        570             Dota 2     A_SHORT  GST-000368       DY     Совместная эволюция стратегий и среды                     Co-evolution     False     0.12960     1
1        570             Dota 2     A_SHORT  GST-000124       GE                                     Жизнь                             Life     False     0.12304     2
2        570             Dota 2     A_SHORT  GST-000243       GS                  Система боевых пропусков               Battle Pass System     False     0.07239     3
3        570             Dota 2     A_SHORT  GST-000325       DY                        Изменение метаигры               Metagame Evolution     False     0.06841     4
4        570             Dota 2     A_SHORT  GST-001099       GM                              Потеря жизни                        Life Loss     False     0.06776     5
5        570             Dota 2     A_SHORT  GST-000232       GS  Система персонализации игрового процесса  Gameplay Personalization System     False     0.06400     6
6        570             Dota 2     A_SHORT  GST-001167       GI                 Кооперативное прохождение                 Cooperative Play     False     0.06028     7
7        570             Dota 2     A_SHORT  GST-000488       DP        Масштабируемость игрового процесса             Gameplay Scalability     False     0.06025     8
8        570             Dota 2     A_SHORT  GST-000670       PE         Удовольствие от игрового процесса               Gameplay Enjoyment     False     0.06025     8
9        570             Dota 2     A_SHORT  GST-001314       GD           Перестраиваемый игровой процесс          Reconfigurable Gameplay     False     0.06025     8
10       570             Dota 2     A_SHORT  GST-000473       DP              Инклюзивность игрового опыта                   Inclusive Play     False     0.05825    11
11       570             Dota 2     A_SHORT  GST-001032       GM                          Скрытый розыгрыш                   Face-down Play     False     0.05825    11
12       570             Dota 2     A_SHORT  GST-001327       GD    Повторное прохождение с преимуществами                    New Game Plus     False     0.05033    13
13       570             Dota 2     A_SHORT  GST-000484       DP            Согласованность игровых циклов          Gameplay Loop Coherence     False     0.04916    14
14       570             Dota 2     A_SHORT  GST-001411       GD                 Система контрольных точек            Checkpoint-based Play      True     0.04843    15
15       570             Dota 2     A_SHORT  GST-001379       GD                     Драфтовая конструкция                 Draft-based Play     False     0.04736    16
16       570             Dota 2     A_SHORT  GST-001377       GD             Предварительная сборка колоды            Constructed Deck Play     False     0.04597    17
1423     570             Dota 2  B_EXTENDED  GST-000207       GS                Система баланса участников       Competitive Balance System     False     0.09688     1
1424     570             Dota 2  B_EXTENDED  GST-001411       GD                 Система контрольных точек            Checkpoint-based Play      True     0.05944     2
1425     570             Dota 2  B_EXTENDED  GST-001379       GD                     Драфтовая конструкция                 Draft-based Play     False     0.05812     3
1426     570             Dota 2  B_EXTENDED  GST-001327       GD    Повторное прохождение с преимуществами                    New Game Plus     False     0.05708     4
1427     570             Dota 2  B_EXTENDED  GST-001020       GM                         Розыгрыш карточки                     Card Playing     False     0.05668     5
1428     570             Dota 2  B_EXTENDED  GST-001249       GI                          Отыгрывание роли                     Role-playing     False     0.05664     6
1429     570             Dota 2  B_EXTENDED  GST-000205       GS                Система подбора участников               Matchmaking System     False     0.05654     7
1430     570             Dota 2  B_EXTENDED  GST-000368       DY     Совместная эволюция стратегий и среды                     Co-evolution     False     0.05654     7
1431     570             Dota 2  B_EXTENDED  GST-001062       GM                         Подбор соперников                      Matchmaking     False     0.05654     7
1432     570             Dota 2  B_EXTENDED  GST-001167       GI                 Кооперативное прохождение                 Cooperative Play     False     0.05518    10
1433     570             Dota 2  B_EXTENDED  GST-000124       GE                                     Жизнь                             Life     False     0.05368    11
1434     570             Dota 2  B_EXTENDED  GST-000473       DP              Инклюзивность игрового опыта                   Inclusive Play     False     0.05333    12
1435     570             Dota 2  B_EXTENDED  GST-001032       GM                          Скрытый розыгрыш                   Face-down Play     False     0.05333    12
1436     570             Dota 2  B_EXTENDED  GST-000023       GE                            Игровой ресурс                    Game Resource      True     0.05243    14
1437     570             Dota 2  B_EXTENDED  GST-000070       GE                          Игровая карточка                        Game Card     False     0.05203    15
1438     570             Dota 2  B_EXTENDED  GST-000011       GE                           Игровой предмет                        Game Item     False     0.05044    16
1439     570             Dota 2  B_EXTENDED  GST-000134       GE                           Игровое событие                       Game Event     False     0.05026    17
1440     570             Dota 2  B_EXTENDED  GST-000191       GS                  Система игрового времени                 Game Time System     False     0.05026    17
1441     570             Dota 2  B_EXTENDED  GST-000024       GE                            Игровая валюта                    Game Currency      True     0.04873    19
1442     570             Dota 2  B_EXTENDED  GST-000035       GE                              Игровые очки                      Game Points      True     0.04834    20
1443     570             Dota 2  B_EXTENDED  GST-000215       GS                    Система игровых знаний            Game Knowledge System     False     0.04834    20
2846  394360  Hearts of Iron IV     A_SHORT  GST-000013       GE                                    Оружие                           Weapon     False     0.14951     1
2847  394360  Hearts of Iron IV     A_SHORT  GST-000050       GE                               Способность                          Ability      True     0.12059     2
2848  394360  Hearts of Iron IV     A_SHORT  GST-000189       GS                Система моделирования мира          World Simulation System     False     0.09969     3
2849  394360  Hearts of Iron IV     A_SHORT  GST-001417       GD                    Адаптивный игровой мир                   Adaptive World     False     0.09912     4
2850  394360  Hearts of Iron IV     A_SHORT  GST-001329       GD                              Открытый мир                       Open World     False     0.09773     5
2851  394360  Hearts of Iron IV     A_SHORT  GST-000453       DP          Последовательность игрового мира                World Consistency     False     0.09685     6
2852  394360  Hearts of Iron IV     A_SHORT  GST-001037       GM                            Сокрытие карты                       Fog of War     False     0.07756     7
2853  394360  Hearts of Iron IV     A_SHORT  GST-000791       TS        Процедурная генерация пространства      Procedural World Generation     False     0.07663     8
2854  394360  Hearts of Iron IV     A_SHORT  GST-001127       GM                   Изменение игровой среды               World State Change     False     0.07470     9
2855  394360  Hearts of Iron IV     A_SHORT  GST-001355       GD             Персональный изменяющийся мир      Personalized Evolving World     False     0.07295    10
2856  394360  Hearts of Iron IV     A_SHORT  GST-000689       PE         Привязанность к виртуальному миру         Virtual World Attachment     False     0.07285    11
2857  394360  Hearts of Iron IV     A_SHORT  GST-001330       GD                   Поэтапное открытие мира      Progressive World Discovery     False     0.07164    12
2858  394360  Hearts of Iron IV     A_SHORT  GST-001193       GI                      Разрешение конфликта              Conflict Resolution      True     0.07155    13
2859  394360  Hearts of Iron IV     A_SHORT  GST-001128       GM                 Постоянное изменение мира          Persistent World Change     False     0.07101    14
2860  394360  Hearts of Iron IV     A_SHORT  GST-000291       DY                       Эскалация конфликта              Conflict Escalation     False     0.06975    15
2861  394360  Hearts of Iron IV     A_SHORT  GST-000292       DY                     Деэскалация конфликта           Conflict De-escalation     False     0.06975    15
2862  394360  Hearts of Iron IV     A_SHORT  GST-000072       GE                      Карточка способности                     Ability Card     False     0.06488    17
2863  394360  Hearts of Iron IV     A_SHORT  GST-000547       PT               Демонстрация личной истории         Personal History Display     False     0.06389    18
2864  394360  Hearts of Iron IV     A_SHORT  GST-000145       GS            Система навыков и способностей         Skill and Ability System     False     0.06357    19
2865  394360  Hearts of Iron IV     A_SHORT  GST-000058       GE                        Набор способностей                      Ability Set     False     0.06137    20
4269  394360  Hearts of Iron IV  B_EXTENDED  GST-001329       GD                              Открытый мир                       Open World     False     0.07324     1
4270  394360  Hearts of Iron IV  B_EXTENDED  GST-001037       GM                            Сокрытие карты                       Fog of War     False     0.07245     2
4271  394360  Hearts of Iron IV  B_EXTENDED  GST-001044       GM                       Разрушение объектов                      Destruction     False     0.05852     3
4272  394360  Hearts of Iron IV  B_EXTENDED  GST-001065       GM                                     Атака                           Attack     False     0.05852     3
4273  394360  Hearts of Iron IV  B_EXTENDED  GST-000094       GE                                      База                             Base     False     0.05617     5
4274  394360  Hearts of Iron IV  B_EXTENDED  GST-000239       GS             Система внутриигровых покупок          In-game Purchase System     False     0.05482     6
4275  394360  Hearts of Iron IV  B_EXTENDED  GST-000189       GS                Система моделирования мира          World Simulation System     False     0.04985     7
4276  394360  Hearts of Iron IV  B_EXTENDED  GST-000095       GE                                    Здание                         Building     False     0.04955     8
4277  394360  Hearts of Iron IV  B_EXTENDED  GST-000951       GM                      Стратегический выбор                 Strategic Choice     False     0.04761     9
4278  394360  Hearts of Iron IV  B_EXTENDED  GST-000169       GS                  Производственная система                Production System      True     0.04720    10
4279  394360  Hearts of Iron IV  B_EXTENDED  GST-000991       GM                              Производство                       Production     False     0.04720    10
4280  394360  Hearts of Iron IV  B_EXTENDED  GST-000443       DP                        Открытость решений                   Open-endedness     False     0.04630    12
4281  394360  Hearts of Iron IV  B_EXTENDED  GST-001287       GD                Альтернативные пути к цели              Multiple Goal Paths     False     0.04583    13
4282  394360  Hearts of Iron IV  B_EXTENDED  GST-000191       GS                  Система игрового времени                 Game Time System     False     0.04482    14
4283  394360  Hearts of Iron IV  B_EXTENDED  GST-001326       GD            Цикл производства и расширения        Production–Expansion Loop     False     0.04297    15
4284  394360  Hearts of Iron IV  B_EXTENDED  GST-000547       PT               Демонстрация личной истории         Personal History Display     False     0.04234    16
4285  394360  Hearts of Iron IV  B_EXTENDED  GST-000322       DY             Возникновение новых стратегий               Strategy Emergence     False     0.04006    17
4286  394360  Hearts of Iron IV  B_EXTENDED  GST-001153       GI            Индивидуальный выбор стратегии               Strategy Selection     False     0.03992    18
4287  394360  Hearts of Iron IV  B_EXTENDED  GST-000323       DY                 Распространение стратегий               Strategy Diffusion     False     0.03879    19
4288  394360  Hearts of Iron IV  B_EXTENDED  GST-001244       GI        Экспериментирование со стратегиями         Strategy Experimentation     False     0.03836    20
5692  413150     Stardew Valley     A_SHORT  GST-000122       GE                               Игровой ход                             Turn     False     0.13738     1
5693  413150     Stardew Valley     A_SHORT  GST-000084       GE                               Рука игрока                             Hand     False     0.13043     2
5694  413150     Stardew Valley     A_SHORT  GST-000124       GE                                     Жизнь                             Life     False     0.13043     2
5695  413150     Stardew Valley     A_SHORT  GST-001360       GD                 Наследственная прогрессия            Inherited Progression     False     0.08653     4
5696  413150     Stardew Valley     A_SHORT  GST-000220       GS                  Система управления рукой           Hand Management System     False     0.07600     5
5697  413150     Stardew Valley     A_SHORT  GST-001380       GD                          Управление рукой                  Hand Management     False     0.07600     5
5698  413150     Stardew Valley     A_SHORT  GST-001073       GM                         Чередование ходов                      Turn-taking      True     0.07492     7
5699  413150     Stardew Valley     A_SHORT  GST-001099       GM                              Потеря жизни                        Life Loss     False     0.07182     8
5700  413150     Stardew Valley     A_SHORT  GST-000058       GE                        Набор способностей                      Ability Set     False     0.06953     9
5701  413150     Stardew Valley     A_SHORT  GST-000983       GM                      Завершение коллекции                   Set Completion     False     0.06826    10
5702  413150     Stardew Valley     A_SHORT  GST-000021       GE                       Коллекционный набор                   Collection Set     False     0.06784    11
5703  413150     Stardew Valley     A_SHORT  GST-000984       GM                         Бонус за комплект                        Set Bonus     False     0.06515    12
5704  413150     Stardew Valley     A_SHORT  GST-000887       TS        Интегрированные редакторы контента            Content Editing Tools     False     0.06085    13
5705  413150     Stardew Valley     A_SHORT  GST-001327       GD    Повторное прохождение с преимуществами                    New Game Plus     False     0.05335    14
5706  413150     Stardew Valley     A_SHORT  GST-001027       GM                          Ограничение руки                  Hand Size Limit     False     0.05149    15
7115  413150     Stardew Valley  B_EXTENDED  GST-000124       GE                                     Жизнь                             Life     False     0.08571     1
7116  413150     Stardew Valley  B_EXTENDED  GST-000179       GS                Система создания предметов                  Crafting System      True     0.07013     2
7117  413150     Stardew Valley  B_EXTENDED  GST-000992       GM                           Конструирование                         Crafting     False     0.07013     2
7118  413150     Stardew Valley  B_EXTENDED  GST-001320       GD                                   Фарминг                          Farming     False     0.05895     4
7119  413150     Stardew Valley  B_EXTENDED  GST-001311       GD                   Открытое решение задачи       Open-ended Problem Solving     False     0.05781     5
7120  413150     Stardew Valley  B_EXTENDED  GST-000201       GS                            Боевая система                    Combat System      True     0.05658     6
7121  413150     Stardew Valley  B_EXTENDED  GST-000122       GE                               Игровой ход                             Turn     False     0.05475     7
7122  413150     Stardew Valley  B_EXTENDED  GST-001099       GM                              Потеря жизни                        Life Loss     False     0.04719     8
7123  413150     Stardew Valley  B_EXTENDED  GST-001358       GD          Формирование комплекта персонажа                  Character Build     False     0.04411     9
7124  413150     Stardew Valley  B_EXTENDED  GST-000200       GS            Система управления сообществом      Community Management System     False     0.04336    10
7125  413150     Stardew Valley  B_EXTENDED  GST-000156       GS               Система сезонного прогресса      Seasonal Progression System     False     0.04258    11
7126  413150     Stardew Valley  B_EXTENDED  GST-000317       DY                   Формирование сообщества              Community Formation     False     0.04233    12
7127  413150     Stardew Valley  B_EXTENDED  GST-000853       TS              Локальное хранение состояний          Local State Persistence     False     0.04170    13
7128  413150     Stardew Valley  B_EXTENDED  GST-001393       GD                         Защита сообщества             Community Protection     False     0.04013    14
7129  413150     Stardew Valley  B_EXTENDED  GST-000001       GE                          Игровой персонаж                 Player Character     False     0.03998    15
7130  413150     Stardew Valley  B_EXTENDED  GST-000318       DY                   Фрагментация сообщества          Community Fragmentation     False     0.03882    16
7131  413150     Stardew Valley  B_EXTENDED  GST-001327       GD    Повторное прохождение с преимуществами                    New Game Plus     False     0.03867    17
7132  413150     Stardew Valley  B_EXTENDED  GST-001354       GD                 Персональное пространство                   Personal Space     False     0.03638    18
7133  413150     Stardew Valley  B_EXTENDED  GST-000092       GE                                   Маршрут                            Route     False     0.03482    19
7134  413150     Stardew Valley  B_EXTENDED  GST-000222       GS                Система карточных сражений               Card Combat System     False     0.03422    20
```

## Воспроизводимость исторического эксперимента

```json
{
  "compared_scores": 8538,
  "mean_absolute_delta": 0.0,
  "max_absolute_delta": 0.0,
  "rank_match_pct": 100.0,
  "numerical_match": true
}
```

## Графические материалы

```json
[
  "outputs/neural/corpus_comparison.png",
  "outputs/neural/tfidf_candidate_coverage.png"
]
```

## Выводы

- TF-IDF используется в качестве базового метода информационного поиска.
- Проведено сопоставление результатов поиска для кратких и расширенных текстовых корпусов.
- Выполнена количественная проверка воспроизводимости исторического эксперимента.

## Ограничения исследования

- Метод ориентирован преимущественно на лексическое сходство.
- Отсутствие лексического совпадения не означает отсутствия игровой сущности.
- Ненулевая близость не доказывает фактического присутствия игровой сущности.

## Следующие шаги

- Сравнение результатов с нейросетью E5.
- Исследование состава Top-10, Top-20, Top-50 и Top-100.
