# GameStudy — Comparative Corpus and TF-IDF Retrieval Baseline

Дата формирования: 2026-12-11T21:15:55.706794+00:00

## Цель исследования

Исследование влияния информационного обогащения описаний Steam на результаты лексического поиска игровых сущностей.

## 1. Характеристики корпусов

```text
 app_id              name  corpus_id  chars  words                                                      text_sha256
 413150    Stardew Valley    A_SHORT    240     43 03f2fb7d09240ca76fce6a1281cba174f13d0479846a653dbbc25dc15e495e7d
 413150    Stardew Valley B_EXTENDED   3750    623 623cd1a58f83147362c323d1a37bdf4b11194fe08c1c55b9b91a6f71da492d71
    570            Dota 2    A_SHORT    319     57 96a962ddc18da76b3e886bcea5b76f2f3ed52d51f67de1cdc698ecb5d1dba6d8
    570            Dota 2 B_EXTENDED   1402    241 f4c507d3dfde4437ae0093382a85265cf425fc2f26321a02292e40b4960c7f73
 394360 Hearts of Iron IV    A_SHORT    221     40 ee7eb756f2c977229b97c4beeaca560265ce25fd578b1d487eaf131d3d6a04c8
 394360 Hearts of Iron IV B_EXTENDED   1370    225 8b931df644b85cd6a9770631fd69d981fe1486ddf70609946205201d915f0e73
```

## 2. Сравнение корпусов

```text
 corpus_id  games  total_words  mean_words
   A_SHORT      3          140   46.666667
B_EXTENDED      3         1089  363.000000
```

## 3. Параметры Taxonomy

```json
{
  "entities": 1423,
  "pilot_entities": 120,
  "representation": "T1",
  "missing_definitions": 8
}
```

## 4. Параметры модели

```json
{
  "method": "TF-IDF",
  "ngram_range": [
    1,
    2
  ],
  "vocabulary": 3386,
  "similarity_matrix_shape": [
    6,
    1423
  ]
}
```

## 5. Результаты поиска

```text
 app_id         game_name  corpus_id  entities  lexical_candidates  pilot_candidates  max_similarity  mean_similarity  candidate_pct
    570            Dota 2    A_SHORT      1423                  17                 1        0.129596         0.000790       1.194659
    570            Dota 2 B_EXTENDED      1423                 116                11        0.096882         0.002554       8.151792
 394360 Hearts of Iron IV    A_SHORT      1423                  56                 9        0.149513         0.002419       3.935348
 394360 Hearts of Iron IV B_EXTENDED      1423                 141                16        0.073235         0.002583       9.908644
 413150    Stardew Valley    A_SHORT      1423                  15                 1        0.137375         0.000857       1.054111
 413150    Stardew Valley B_EXTENDED      1423                 171                15        0.085706         0.002279      12.016866
```

## 6. Наиболее релевантные кандидаты

```text
 app_id         game_name  corpus_id  entity_id class_id                                  name_ru                         name_en  in_pilot  similarity  rank
    570            Dota 2    A_SHORT GST-000368       DY    Совместная эволюция стратегий и среды                    Co-evolution     False    0.129596     1
    570            Dota 2    A_SHORT GST-000124       GE                                    Жизнь                            Life     False    0.123045     2
    570            Dota 2    A_SHORT GST-000243       GS                 Система боевых пропусков              Battle Pass System     False    0.072391     3
    570            Dota 2    A_SHORT GST-000325       DY                       Изменение метаигры              Metagame Evolution     False    0.068412     4
    570            Dota 2    A_SHORT GST-001099       GM                             Потеря жизни                       Life Loss     False    0.067756     5
    570            Dota 2    A_SHORT GST-000232       GS Система персонализации игрового процесса Gameplay Personalization System     False    0.063997     6
    570            Dota 2    A_SHORT GST-001167       GI                Кооперативное прохождение                Cooperative Play     False    0.060276     7
    570            Dota 2    A_SHORT GST-000488       DP       Масштабируемость игрового процесса            Gameplay Scalability     False    0.060246     8
    570            Dota 2    A_SHORT GST-000670       PE        Удовольствие от игрового процесса              Gameplay Enjoyment     False    0.060246     8
    570            Dota 2    A_SHORT GST-001314       GD          Перестраиваемый игровой процесс         Reconfigurable Gameplay     False    0.060246     8
    570            Dota 2    A_SHORT GST-000473       DP             Инклюзивность игрового опыта                  Inclusive Play     False    0.058249    11
    570            Dota 2    A_SHORT GST-001032       GM                         Скрытый розыгрыш                  Face-down Play     False    0.058249    11
    570            Dota 2    A_SHORT GST-001327       GD   Повторное прохождение с преимуществами                   New Game Plus     False    0.050326    13
    570            Dota 2    A_SHORT GST-000484       DP           Согласованность игровых циклов         Gameplay Loop Coherence     False    0.049160    14
    570            Dota 2    A_SHORT GST-001411       GD                Система контрольных точек           Checkpoint-based Play      True    0.048430    15
    570            Dota 2    A_SHORT GST-001379       GD                    Драфтовая конструкция                Draft-based Play     False    0.047360    16
    570            Dota 2    A_SHORT GST-001377       GD            Предварительная сборка колоды           Constructed Deck Play     False    0.045968    17
    570            Dota 2 B_EXTENDED GST-000207       GS               Система баланса участников      Competitive Balance System     False    0.096882     1
    570            Dota 2 B_EXTENDED GST-001411       GD                Система контрольных точек           Checkpoint-based Play      True    0.059438     2
    570            Dota 2 B_EXTENDED GST-001379       GD                    Драфтовая конструкция                Draft-based Play     False    0.058124     3
    570            Dota 2 B_EXTENDED GST-001327       GD   Повторное прохождение с преимуществами                   New Game Plus     False    0.057079     4
    570            Dota 2 B_EXTENDED GST-001020       GM                        Розыгрыш карточки                    Card Playing     False    0.056685     5
    570            Dota 2 B_EXTENDED GST-001249       GI                         Отыгрывание роли                    Role-playing     False    0.056638     6
    570            Dota 2 B_EXTENDED GST-000205       GS               Система подбора участников              Matchmaking System     False    0.056536     7
    570            Dota 2 B_EXTENDED GST-000368       DY    Совместная эволюция стратегий и среды                    Co-evolution     False    0.056536     7
    570            Dota 2 B_EXTENDED GST-001062       GM                        Подбор соперников                     Matchmaking     False    0.056536     7
    570            Dota 2 B_EXTENDED GST-001167       GI                Кооперативное прохождение                Cooperative Play     False    0.055184    10
    570            Dota 2 B_EXTENDED GST-000124       GE                                    Жизнь                            Life     False    0.053678    11
    570            Dota 2 B_EXTENDED GST-000473       DP             Инклюзивность игрового опыта                  Inclusive Play     False    0.053328    12
    570            Dota 2 B_EXTENDED GST-001032       GM                         Скрытый розыгрыш                  Face-down Play     False    0.053328    12
    570            Dota 2 B_EXTENDED GST-000023       GE                           Игровой ресурс                   Game Resource      True    0.052428    14
    570            Dota 2 B_EXTENDED GST-000070       GE                         Игровая карточка                       Game Card     False    0.052026    15
    570            Dota 2 B_EXTENDED GST-000011       GE                          Игровой предмет                       Game Item     False    0.050438    16
    570            Dota 2 B_EXTENDED GST-000134       GE                          Игровое событие                      Game Event     False    0.050256    17
    570            Dota 2 B_EXTENDED GST-000191       GS                 Система игрового времени                Game Time System     False    0.050256    17
    570            Dota 2 B_EXTENDED GST-000024       GE                           Игровая валюта                   Game Currency      True    0.048726    19
    570            Dota 2 B_EXTENDED GST-000035       GE                             Игровые очки                     Game Points      True    0.048343    20
    570            Dota 2 B_EXTENDED GST-000215       GS                   Система игровых знаний           Game Knowledge System     False    0.048343    20
 394360 Hearts of Iron IV    A_SHORT GST-000013       GE                                   Оружие                          Weapon     False    0.149513     1
 394360 Hearts of Iron IV    A_SHORT GST-000050       GE                              Способность                         Ability      True    0.120593     2
 394360 Hearts of Iron IV    A_SHORT GST-000189       GS               Система моделирования мира         World Simulation System     False    0.099686     3
 394360 Hearts of Iron IV    A_SHORT GST-001417       GD                   Адаптивный игровой мир                  Adaptive World     False    0.099119     4
 394360 Hearts of Iron IV    A_SHORT GST-001329       GD                             Открытый мир                      Open World     False    0.097730     5
 394360 Hearts of Iron IV    A_SHORT GST-000453       DP         Последовательность игрового мира               World Consistency     False    0.096849     6
 394360 Hearts of Iron IV    A_SHORT GST-001037       GM                           Сокрытие карты                      Fog of War     False    0.077564     7
 394360 Hearts of Iron IV    A_SHORT GST-000791       TS       Процедурная генерация пространства     Procedural World Generation     False    0.076631     8
 394360 Hearts of Iron IV    A_SHORT GST-001127       GM                  Изменение игровой среды              World State Change     False    0.074702     9
 394360 Hearts of Iron IV    A_SHORT GST-001355       GD            Персональный изменяющийся мир     Personalized Evolving World     False    0.072950    10
 394360 Hearts of Iron IV    A_SHORT GST-000689       PE        Привязанность к виртуальному миру        Virtual World Attachment     False    0.072853    11
 394360 Hearts of Iron IV    A_SHORT GST-001330       GD                  Поэтапное открытие мира     Progressive World Discovery     False    0.071640    12
 394360 Hearts of Iron IV    A_SHORT GST-001193       GI                     Разрешение конфликта             Conflict Resolution      True    0.071547    13
 394360 Hearts of Iron IV    A_SHORT GST-001128       GM                Постоянное изменение мира         Persistent World Change     False    0.071007    14
 394360 Hearts of Iron IV    A_SHORT GST-000291       DY                      Эскалация конфликта             Conflict Escalation     False    0.069753    15
 394360 Hearts of Iron IV    A_SHORT GST-000292       DY                    Деэскалация конфликта          Conflict De-escalation     False    0.069753    15
 394360 Hearts of Iron IV    A_SHORT GST-000072       GE                     Карточка способности                    Ability Card     False    0.064877    17
 394360 Hearts of Iron IV    A_SHORT GST-000547       PT              Демонстрация личной истории        Personal History Display     False    0.063891    18
 394360 Hearts of Iron IV    A_SHORT GST-000145       GS           Система навыков и способностей        Skill and Ability System     False    0.063566    19
 394360 Hearts of Iron IV    A_SHORT GST-000058       GE                       Набор способностей                     Ability Set     False    0.061370    20
 394360 Hearts of Iron IV B_EXTENDED GST-001329       GD                             Открытый мир                      Open World     False    0.073235     1
 394360 Hearts of Iron IV B_EXTENDED GST-001037       GM                           Сокрытие карты                      Fog of War     False    0.072448     2
 394360 Hearts of Iron IV B_EXTENDED GST-001044       GM                      Разрушение объектов                     Destruction     False    0.058522     3
 394360 Hearts of Iron IV B_EXTENDED GST-001065       GM                                    Атака                          Attack     False    0.058522     3
 394360 Hearts of Iron IV B_EXTENDED GST-000094       GE                                     База                            Base     False    0.056173     5
 394360 Hearts of Iron IV B_EXTENDED GST-000239       GS            Система внутриигровых покупок         In-game Purchase System     False    0.054818     6
 394360 Hearts of Iron IV B_EXTENDED GST-000189       GS               Система моделирования мира         World Simulation System     False    0.049852     7
 394360 Hearts of Iron IV B_EXTENDED GST-000095       GE                                   Здание                        Building     False    0.049551     8
 394360 Hearts of Iron IV B_EXTENDED GST-000951       GM                     Стратегический выбор                Strategic Choice     False    0.047606     9
 394360 Hearts of Iron IV B_EXTENDED GST-000169       GS                 Производственная система               Production System      True    0.047202    10
 394360 Hearts of Iron IV B_EXTENDED GST-000991       GM                             Производство                      Production     False    0.047202    10
 394360 Hearts of Iron IV B_EXTENDED GST-000443       DP                       Открытость решений                  Open-endedness     False    0.046303    12
 394360 Hearts of Iron IV B_EXTENDED GST-001287       GD               Альтернативные пути к цели             Multiple Goal Paths     False    0.045826    13
 394360 Hearts of Iron IV B_EXTENDED GST-000191       GS                 Система игрового времени                Game Time System     False    0.044819    14
 394360 Hearts of Iron IV B_EXTENDED GST-001326       GD           Цикл производства и расширения       Production–Expansion Loop     False    0.042974    15
 394360 Hearts of Iron IV B_EXTENDED GST-000547       PT              Демонстрация личной истории        Personal History Display     False    0.042342    16
 394360 Hearts of Iron IV B_EXTENDED GST-000322       DY            Возникновение новых стратегий              Strategy Emergence     False    0.040062    17
 394360 Hearts of Iron IV B_EXTENDED GST-001153       GI           Индивидуальный выбор стратегии              Strategy Selection     False    0.039920    18
 394360 Hearts of Iron IV B_EXTENDED GST-000323       DY                Распространение стратегий              Strategy Diffusion     False    0.038792    19
 394360 Hearts of Iron IV B_EXTENDED GST-001244       GI       Экспериментирование со стратегиями        Strategy Experimentation     False    0.038362    20
 413150    Stardew Valley    A_SHORT GST-000122       GE                              Игровой ход                            Turn     False    0.137375     1
 413150    Stardew Valley    A_SHORT GST-000084       GE                              Рука игрока                            Hand     False    0.130431     2
 413150    Stardew Valley    A_SHORT GST-000124       GE                                    Жизнь                            Life     False    0.130431     2
 413150    Stardew Valley    A_SHORT GST-001360       GD                Наследственная прогрессия           Inherited Progression     False    0.086531     4
 413150    Stardew Valley    A_SHORT GST-000220       GS                 Система управления рукой          Hand Management System     False    0.076003     5
 413150    Stardew Valley    A_SHORT GST-001380       GD                         Управление рукой                 Hand Management     False    0.076003     5
 413150    Stardew Valley    A_SHORT GST-001073       GM                        Чередование ходов                     Turn-taking      True    0.074917     7
 413150    Stardew Valley    A_SHORT GST-001099       GM                             Потеря жизни                       Life Loss     False    0.071823     8
 413150    Stardew Valley    A_SHORT GST-000058       GE                       Набор способностей                     Ability Set     False    0.069532     9
 413150    Stardew Valley    A_SHORT GST-000983       GM                     Завершение коллекции                  Set Completion     False    0.068260    10
 413150    Stardew Valley    A_SHORT GST-000021       GE                      Коллекционный набор                  Collection Set     False    0.067839    11
 413150    Stardew Valley    A_SHORT GST-000984       GM                        Бонус за комплект                       Set Bonus     False    0.065148    12
 413150    Stardew Valley    A_SHORT GST-000887       TS       Интегрированные редакторы контента           Content Editing Tools     False    0.060853    13
 413150    Stardew Valley    A_SHORT GST-001327       GD   Повторное прохождение с преимуществами                   New Game Plus     False    0.053347    14
 413150    Stardew Valley    A_SHORT GST-001027       GM                         Ограничение руки                 Hand Size Limit     False    0.051490    15
 413150    Stardew Valley B_EXTENDED GST-000124       GE                                    Жизнь                            Life     False    0.085706     1
 413150    Stardew Valley B_EXTENDED GST-000179       GS               Система создания предметов                 Crafting System      True    0.070132     2
 413150    Stardew Valley B_EXTENDED GST-000992       GM                          Конструирование                        Crafting     False    0.070132     2
 413150    Stardew Valley B_EXTENDED GST-001320       GD                                  Фарминг                         Farming     False    0.058948     4
 413150    Stardew Valley B_EXTENDED GST-001311       GD                  Открытое решение задачи      Open-ended Problem Solving     False    0.057813     5
 413150    Stardew Valley B_EXTENDED GST-000201       GS                           Боевая система                   Combat System      True    0.056582     6
 413150    Stardew Valley B_EXTENDED GST-000122       GE                              Игровой ход                            Turn     False    0.054746     7
 413150    Stardew Valley B_EXTENDED GST-001099       GM                             Потеря жизни                       Life Loss     False    0.047195     8
 413150    Stardew Valley B_EXTENDED GST-001358       GD         Формирование комплекта персонажа                 Character Build     False    0.044111     9
 413150    Stardew Valley B_EXTENDED GST-000200       GS           Система управления сообществом     Community Management System     False    0.043355    10
 413150    Stardew Valley B_EXTENDED GST-000156       GS              Система сезонного прогресса     Seasonal Progression System     False    0.042579    11
 413150    Stardew Valley B_EXTENDED GST-000317       DY                  Формирование сообщества             Community Formation     False    0.042326    12
 413150    Stardew Valley B_EXTENDED GST-000853       TS             Локальное хранение состояний         Local State Persistence     False    0.041703    13
 413150    Stardew Valley B_EXTENDED GST-001393       GD                        Защита сообщества            Community Protection     False    0.040128    14
 413150    Stardew Valley B_EXTENDED GST-000001       GE                         Игровой персонаж                Player Character     False    0.039984    15
 413150    Stardew Valley B_EXTENDED GST-000318       DY                  Фрагментация сообщества         Community Fragmentation     False    0.038823    16
 413150    Stardew Valley B_EXTENDED GST-001327       GD   Повторное прохождение с преимуществами                   New Game Plus     False    0.038667    17
 413150    Stardew Valley B_EXTENDED GST-001354       GD                Персональное пространство                  Personal Space     False    0.036379    18
 413150    Stardew Valley B_EXTENDED GST-000092       GE                                  Маршрут                           Route     False    0.034816    19
 413150    Stardew Valley B_EXTENDED GST-000222       GS               Система карточных сражений              Card Combat System     False    0.034223    20
```

## 7. Экономика исследования

```json
{
  "paid_llm_requests": 0,
  "additional_cost_rub": 0
}
```

## Выводы

- Подготовлены два сопоставимых корпуса.
- Выполнен лексический поиск по Taxonomy.
- Сформирован базовый реестр кандидатов.
- Получена основа для сравнения с мультиязычными embeddings.

## Ограничения исследования

- Лексическая близость не подтверждает наличие игровой сущности.
- TF-IDF ограниченно учитывает синонимию.
- Эталонная разметка пока отсутствует.
- Расширенные описания остаются маркетинговыми материалами.
- Оценки TF-IDF зависят от состава корпуса.

## Следующие шаги

- Мультиязычное векторное представление.
- Сравнение методов поиска.
- Интеграция свидетельств.
- Операциональная идентификация.
