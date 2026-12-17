# GameStudy — Нейросетевой семантический поиск

Дата формирования: 2026-12-17T05:56:32.680362+00:00

## Цель исследования

Воспроизведение исторического эксперимента семантического поиска игровых сущностей и количественная оценка воспроизводимости его результатов.

## Конфигурация поиска

```json
{
  "model": "intfloat/multilingual-e5-small",
  "similarity": "cosine similarity",
  "aggregation": "maximum chunk similarity",
  "representations": {
    "T1": "text_t1",
    "T2": "text_t2",
    "T3": "text_t3"
  },
  "games": 3,
  "documents": 6,
  "chunks": 28,
  "entities": 1423,
  "candidate_scores": 25614
}
```

## Распределение оценок семантического сходства

```text
                 count      mean       std       min       25%       50%       75%       max
representation                                                                              
T1              8538.0  0.786597  0.017544  0.718538  0.774327  0.786291  0.798042  0.896428
T2              8538.0  0.761370  0.021267  0.682221  0.746843  0.761512  0.775671  0.853487
T3              8538.0  0.764920  0.023211  0.681722  0.748063  0.765131  0.781386  0.863981
```

## Сводная статистика по играм и корпусам

```text
        game_name  corpus_id representation  count     mean   median      min      max
           Dota 2    A_SHORT             T1   1423 0.771211 0.771020 0.718538 0.823869
           Dota 2    A_SHORT             T2   1423 0.741030 0.741139 0.682221 0.793344
           Dota 2    A_SHORT             T3   1423 0.741324 0.741010 0.681722 0.792282
           Dota 2 B_EXTENDED             T1   1423 0.798104 0.796114 0.738197 0.896428
           Dota 2 B_EXTENDED             T2   1423 0.779859 0.778075 0.730167 0.853487
           Dota 2 B_EXTENDED             T3   1423 0.785770 0.785241 0.730151 0.863981
Hearts of Iron IV    A_SHORT             T1   1423 0.780812 0.780269 0.728772 0.846634
Hearts of Iron IV    A_SHORT             T2   1423 0.750184 0.749316 0.708766 0.811965
Hearts of Iron IV    A_SHORT             T3   1423 0.749628 0.749043 0.694249 0.818099
Hearts of Iron IV B_EXTENDED             T1   1423 0.779619 0.779157 0.738308 0.840788
Hearts of Iron IV B_EXTENDED             T2   1423 0.764680 0.764011 0.717901 0.820866
Hearts of Iron IV B_EXTENDED             T3   1423 0.769405 0.768995 0.723708 0.832752
   Stardew Valley    A_SHORT             T1   1423 0.790864 0.791332 0.740686 0.858840
   Stardew Valley    A_SHORT             T2   1423 0.755045 0.754529 0.702412 0.819363
   Stardew Valley    A_SHORT             T3   1423 0.758752 0.758736 0.709907 0.813160
   Stardew Valley B_EXTENDED             T1   1423 0.798974 0.799025 0.753276 0.854239
   Stardew Valley B_EXTENDED             T2   1423 0.777422 0.776946 0.737474 0.843783
   Stardew Valley B_EXTENDED             T3   1423 0.784640 0.784274 0.738497 0.837594
```

## Воспроизводимость исторического эксперимента

```json
{
  "compared_scores": 25614,
  "mean_absolute_delta": 9.869953231753505e-09,
  "max_absolute_delta": 2.9798889134013962e-08,
  "rank_match_pct": 100.0,
  "chunk_match_pct": 100.0
}
```

## Примеры Top-10 кандидатов T3

```text
        entity_id class_id                                name_ru                          name_en  in_pilot  app_id          game_name   corpus_id representation  similarity           best_chunk_id  rank
2846   GST-001127       GM                Изменение игровой среды               World State Change     False     570             Dota 2     A_SHORT             T3     0.79228        570_A_SHORT_0000     1
2847   GST-001325       GD             Ежедневный цикл активности              Daily Activity Loop     False     570             Dota 2     A_SHORT             T3     0.78899        570_A_SHORT_0000     2
2848   GST-001242       GI    Создание пользовательского контента  User-generated Content Creation      True     570             Dota 2     A_SHORT             T3     0.78667        570_A_SHORT_0000     3
2849   GST-000008       GE                         Профиль игрока                   Player Profile     False     570             Dota 2     A_SHORT             T3     0.78644        570_A_SHORT_0000     4
2850   GST-001419       GD          Развивающиеся отношения с NPC       Evolving NPC Relationships     False     570             Dota 2     A_SHORT             T3     0.78542        570_A_SHORT_0000     5
2851   GST-001284       GD              Коллективная великая цель             Collective Epic Goal     False     570             Dota 2     A_SHORT             T3     0.78511        570_A_SHORT_0000     6
2852   GST-000876       TS              Аналитика игровых событий                  Event Analytics     False     570             Dota 2     A_SHORT             T3     0.78500        570_A_SHORT_0000     7
2853   GST-001282       GD                     Ежедневные задания                     Daily Quests     False     570             Dota 2     A_SHORT             T3     0.78310        570_A_SHORT_0000     8
2854   GST-001350       GD             Динамическое повествование                Dynamic Narrative     False     570             Dota 2     A_SHORT             T3     0.78284        570_A_SHORT_0000     9
2855   GST-001417       GD                 Адаптивный игровой мир                   Adaptive World     False     570             Dota 2     A_SHORT             T3     0.78280        570_A_SHORT_0000    10
7115   GST-000205       GS             Система подбора участников               Matchmaking System     False     570             Dota 2  B_EXTENDED             T3     0.86398     570_B_EXTENDED_0225     1
7116   GST-000421       DP                   Баланс игровых ролей                     Role Balance     False     570             Dota 2  B_EXTENDED             T3     0.85241     570_B_EXTENDED_0090     2
7117   GST-000215       GS                 Система игровых знаний            Game Knowledge System     False     570             Dota 2  B_EXTENDED             T3     0.84552     570_B_EXTENDED_0225     3
7118   GST-000223       GS                Система обучения игрока                  Tutorial System     False     570             Dota 2  B_EXTENDED             T3     0.84241     570_B_EXTENDED_0225     4
7119   GST-000877       TS                Поведенческая аналитика             Behavioral Analytics     False     570             Dota 2  B_EXTENDED             T3     0.84211     570_B_EXTENDED_0225     5
7120   GST-000228       GS    Система сохранения и восстановления         Save and Recovery System     False     570             Dota 2  B_EXTENDED             T3     0.84171     570_B_EXTENDED_0225     6
7121   GST-000947       GM           Комплексная проверка навыков                  Skill Challenge     False     570             Dota 2  B_EXTENDED             T3     0.83966     570_B_EXTENDED_0225     7
7122   GST-000207       GS             Система баланса участников       Competitive Balance System     False     570             Dota 2  B_EXTENDED             T3     0.83819     570_B_EXTENDED_0090     8
7123   GST-000851       TS           Алгоритмы подбора участников           Matchmaking Algorithms     False     570             Dota 2  B_EXTENDED             T3     0.83811     570_B_EXTENDED_0180     9
7124   GST-000145       GS         Система навыков и способностей         Skill and Ability System     False     570             Dota 2  B_EXTENDED             T3     0.83574     570_B_EXTENDED_0225    10
11384  GST-000296       DY            Концентрация игровой власти              Power Concentration     False  394360  Hearts of Iron IV     A_SHORT             T3     0.81810     394360_A_SHORT_0000     1
11385  GST-001183       GI          Стратегическое противостояние                Strategic Rivalry     False  394360  Hearts of Iron IV     A_SHORT             T3     0.81113     394360_A_SHORT_0000     2
11386  GST-000298       DY                 Обострение конкуренции      Competition Intensification     False  394360  Hearts of Iron IV     A_SHORT             T3     0.80151     394360_A_SHORT_0000     3
11387  GST-001339       GD                     Нарративная миссия                Narrative Mission     False  394360  Hearts of Iron IV     A_SHORT             T3     0.79942     394360_A_SHORT_0000     4
11388  GST-000382       DP                Вариативность стратегий              Strategic Diversity     False  394360  Hearts of Iron IV     A_SHORT             T3     0.79892     394360_A_SHORT_0000     5
11389  GST-001127       GM                Изменение игровой среды               World State Change     False  394360  Hearts of Iron IV     A_SHORT             T3     0.79775     394360_A_SHORT_0000     6
11390  GST-000324       DY                Доминирование стратегии               Strategy Dominance     False  394360  Hearts of Iron IV     A_SHORT             T3     0.79717     394360_A_SHORT_0000     7
11391  GST-000201       GS                         Боевая система                    Combat System      True  394360  Hearts of Iron IV     A_SHORT             T3     0.79710     394360_A_SHORT_0000     8
11392  GST-000290       DY                       Гонка вооружений                        Arms Race     False  394360  Hearts of Iron IV     A_SHORT             T3     0.79692     394360_A_SHORT_0000     9
11393  GST-000951       GM                   Стратегический выбор                 Strategic Choice     False  394360  Hearts of Iron IV     A_SHORT             T3     0.79409     394360_A_SHORT_0000    10
15653  GST-001183       GI          Стратегическое противостояние                Strategic Rivalry     False  394360  Hearts of Iron IV  B_EXTENDED             T3     0.83275  394360_B_EXTENDED_0045     1
15654  GST-000296       DY            Концентрация игровой власти              Power Concentration     False  394360  Hearts of Iron IV  B_EXTENDED             T3     0.82242  394360_B_EXTENDED_0135     2
15655  GST-000292       DY                  Деэскалация конфликта           Conflict De-escalation     False  394360  Hearts of Iron IV  B_EXTENDED             T3     0.81536  394360_B_EXTENDED_0045     3
15656  GST-000330       DY             Стратегическая цикличность       Cyclical Strategy Dynamics     False  394360  Hearts of Iron IV  B_EXTENDED             T3     0.81466  394360_B_EXTENDED_0045     4
15657  GST-000199       GS                     Система дипломатии                 Diplomacy System     False  394360  Hearts of Iron IV  B_EXTENDED             T3     0.81434  394360_B_EXTENDED_0045     5
15658  GST-001044       GM                    Разрушение объектов                      Destruction     False  394360  Hearts of Iron IV  B_EXTENDED             T3     0.81315  394360_B_EXTENDED_0135     6
15659  GST-000338       DY                       Деградация среды        Environmental Degradation     False  394360  Hearts of Iron IV  B_EXTENDED             T3     0.81295  394360_B_EXTENDED_0135     7
15660  GST-001147       GI            Стратегическое планирование               Strategic Planning      True  394360  Hearts of Iron IV  B_EXTENDED             T3     0.81227  394360_B_EXTENDED_0090     8
15661  GST-000324       DY                Доминирование стратегии               Strategy Dominance     False  394360  Hearts of Iron IV  B_EXTENDED             T3     0.81193  394360_B_EXTENDED_0045     9
15662  GST-000327       DY          Стратегическая диверсификация        Strategic Diversification     False  394360  Hearts of Iron IV  B_EXTENDED             T3     0.81152  394360_B_EXTENDED_0090    10
19922  GST-000985       GM                           Наследование                      Inheritance     False  413150     Stardew Valley     A_SHORT             T3     0.81316     413150_A_SHORT_0000     1
19923  GST-001360       GD              Наследственная прогрессия            Inherited Progression     False  413150     Stardew Valley     A_SHORT             T3     0.80881     413150_A_SHORT_0000     2
19924  GST-000744       PE                      Ощущение наследия                 Perceived Legacy     False  413150     Stardew Valley     A_SHORT             T3     0.80622     413150_A_SHORT_0000     3
19925  GST-001043       GM                          Строительство                     Construction     False  413150     Stardew Valley     A_SHORT             T3     0.80595     413150_A_SHORT_0000     4
19926  GST-000184       GS                   Система наследования               Inheritance System     False  413150     Stardew Valley     A_SHORT             T3     0.80587     413150_A_SHORT_0000     5
19927  GST-000640       PE               Ориентация на мастерство         Mastery Goal Orientation     False  413150     Stardew Valley     A_SHORT             T3     0.80443     413150_A_SHORT_0000     6
19928  GST-000544       PT  Вовлечение в самостоятельное создание        Self-creation Involvement     False  413150     Stardew Valley     A_SHORT             T3     0.80382     413150_A_SHORT_0000     7
19929  GST-000364       DY             Эмерджентное повествование               Emergent Narrative     False  413150     Stardew Valley     A_SHORT             T3     0.80056     413150_A_SHORT_0000     8
19930  GST-001318       GD              Генеративное сотворчество           Generative Co-creation     False  413150     Stardew Valley     A_SHORT             T3     0.79918     413150_A_SHORT_0000     9
19931  GST-001127       GM                Изменение игровой среды               World State Change     False  413150     Stardew Valley     A_SHORT             T3     0.79900     413150_A_SHORT_0000    10
24191  GST-000179       GS             Система создания предметов                  Crafting System      True  413150     Stardew Valley  B_EXTENDED             T3     0.83759  413150_B_EXTENDED_0540     1
24192  GST-001358       GD       Формирование комплекта персонажа                  Character Build     False  413150     Stardew Valley  B_EXTENDED             T3     0.83298  413150_B_EXTENDED_0540     2
24193  GST-001332       GD                        Скрытые секреты                   Hidden Secrets     False  413150     Stardew Valley  B_EXTENDED             T3     0.82744  413150_B_EXTENDED_0315     3
24194  GST-000544       PT  Вовлечение в самостоятельное создание        Self-creation Involvement     False  413150     Stardew Valley  B_EXTENDED             T3     0.82713  413150_B_EXTENDED_0540     4
24195  GST-000238       GS       Рекомендательная игровая система    In-game Recommendation System     False  413150     Stardew Valley  B_EXTENDED             T3     0.82586  413150_B_EXTENDED_0540     5
24196  GST-000442       DP                   Поддержка творчества               Creativity Support     False  413150     Stardew Valley  B_EXTENDED             T3     0.82411  413150_B_EXTENDED_0585     6
24197  GST-000145       GS         Система навыков и способностей         Skill and Ability System     False  413150     Stardew Valley  B_EXTENDED             T3     0.82331  413150_B_EXTENDED_0540     7
24198  GST-000095       GE                                 Здание                         Building     False  413150     Stardew Valley  B_EXTENDED             T3     0.82257  413150_B_EXTENDED_0585     8
24199  GST-001322       GD                Цикл добычи и улучшения                Loot–Upgrade Loop     False  413150     Stardew Valley  B_EXTENDED             T3     0.82255  413150_B_EXTENDED_0540     9
24200  GST-000365       DY          Самоорганизация игровой среды  Environmental Self-organization     False  413150     Stardew Valley  B_EXTENDED             T3     0.82247  413150_B_EXTENDED_0045    10
```

## Графические материалы

```json
[
  "outputs/neural/semantic_distribution.png"
]
```

## Выводы

- Выполнен нейросетевой семантический поиск игровых сущностей.
- Для каждой сущности определена максимальная семантическая близость к текстовым фрагментам соответствующего корпуса.
- Проведена количественная оценка воспроизводимости исторических результатов.

## Ограничения исследования

- Косинусная близость не является вероятностью наличия игровой сущности.
- Максимальное сходство может увеличиваться при увеличении числа текстовых фрагментов.
- Отсутствует экспертная разметка релевантности всех кандидатов.
- Невозможно достоверно оценить Precision, Recall и F1-score распознавания.
- Нейросетевой поиск формирует кандидатов для последующей содержательной проверки.

## Следующие шаги

- Сравнение TF-IDF и E5.
- Расчёт коэффициентов Жаккара для Top-10, Top-20, Top-50 и Top-100.
- Исследование покрытия пилотных сущностей GameStudy Codebook.
