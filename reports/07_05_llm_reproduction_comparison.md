# GameStudy — Анализ устойчивости результатов LLM-идентификации

Дата формирования: 2026-12-17T07:11:42.688476+00:00

## Цель исследования

Оценка согласованности результатов исторического и повторного экспериментов при использовании неизменных исследовательских запросов.

## Результаты локального восстановления

```text
 app_id         game_name                               run_id  annotations  positive  unknown  validation_passed
 413150    Stardew Valley 61232902-bcc0-5d95-a280-276fda1272fd           20         6       14               True
 394360 Hearts of Iron IV 9cabf741-d486-597d-9164-3a4b2c67b605           20         5       15               True
    570            Dota 2 fc558e67-f2aa-5888-9176-f02f4bb46a18           20         0       20               True
```

## Журнал технических преобразований

```text
 app_id         game_name                       object_id                   field                   old_value                                                new_value                           reason                                       added_evidence_ids
 413150    Stardew Valley EXT-EVD-413150-22e3fb54e1510b14         evidence.status PRELIMINARY_SOURCE_REVIEWED                                     EXTRACTED_UNREVIEWED             Schema compatibility                                                      NaN
 413150    Stardew Valley EXT-EVD-413150-6508a71b4701d241         evidence.status PRELIMINARY_SOURCE_REVIEWED                                     EXTRACTED_UNREVIEWED             Schema compatibility                                                      NaN
 394360 Hearts of Iron IV EXT-EVD-394360-9242a8804f8317c8         evidence.status PRELIMINARY_SOURCE_REVIEWED                                     EXTRACTED_UNREVIEWED             Schema compatibility                                                      NaN
 394360 Hearts of Iron IV EXT-EVD-394360-41b7314365184989         evidence.status PRELIMINARY_SOURCE_REVIEWED                                     EXTRACTED_UNREVIEWED             Schema compatibility                                                      NaN
 394360 Hearts of Iron IV                      GST-001202                presence                           1                                                      NaN Mandatory criteria not fully met                                                      NaN
    570            Dota 2    EXT-EVD-570-4a63eb1a8c902aac         evidence.status PRELIMINARY_SOURCE_REVIEWED                                     EXTRACTED_UNREVIEWED             Schema compatibility                                                      NaN
    570            Dota 2    EXT-EVD-570-a7a2fcffaf8fe84b         evidence.status PRELIMINARY_SOURCE_REVIEWED                                     EXTRACTED_UNREVIEWED             Schema compatibility                                                      NaN
    570            Dota 2                      GST-000023 annotation.evidence_ids                          [] [EVD-570-9a6e0530b766024f, EXT-EVD-570-4a63eb1a8c902aac]   Criterion evidence consistency [EVD-570-9a6e0530b766024f, EXT-EVD-570-4a63eb1a8c902aac]
    570            Dota 2                      GST-001175 annotation.evidence_ids                          [] [EVD-570-9f4f03b2e27b8b8a, EXT-EVD-570-a7a2fcffaf8fe84b]   Criterion evidence consistency [EVD-570-9f4f03b2e27b8b8a, EXT-EVD-570-a7a2fcffaf8fe84b]
    570            Dota 2                      GST-000498 annotation.evidence_ids                          []     [EVD-570-9a6e0530b766024f, EVD-570-a196cda31dc8d92c]   Criterion evidence consistency     [EVD-570-9a6e0530b766024f, EVD-570-a196cda31dc8d92c]
```

## Ошибки восстановления

```text
Empty DataFrame
Columns: [app_id, game_name, error_type, error]
Index: []
```

## Основные показатели

```json
{
  "compared_annotations": 60,
  "presence_agreement": 0.9333333333333333,
  "cohen_kappa": 0.7604790419161677,
  "matching_decisions": 56
}
```

## Матрица переходов

```text
status_new  POSITIVE  UNKNOWN  NEGATIVE
status_old                             
POSITIVE           8        1         0
UNKNOWN            3       48         0
NEGATIVE           0        0         0
```

## Согласованность по играм

```text
        game_name  entities  historical_positive  reproduced_positive  matching_decisions  agreement  agreement_pct
           Dota 2        20                    0                    0                  20        1.0          100.0
Hearts of Iron IV        20                    3                    5                  18        0.9           90.0
   Stardew Valley        20                    6                    6                  18        0.9           90.0
```

## Изменившиеся решения

```text
            game_name   entity_id                          name_ru status_old status_new                                                                                                                                            rationale_old                                                                                                                  rationale_new
35  Hearts of Iron IV  GST-001147      Стратегическое планирование    UNKNOWN   POSITIVE                  Для OBS01 допускается только AVAILABLE, но наличие возможностей долгосрочного планирования не документировано достаточно для критериев.                        Документация подтверждает возможность долгосрочного планирования, но не факт его осуществления игроком.
36  Hearts of Iron IV  GST-001175                     Соревнование    UNKNOWN   POSITIVE  Описана война против идеологических противников как игровой процесс, но это не доказывает состязательный режим с сопоставлением результатов участников.  Правила игры в официальном описании подтверждают возможность соперничества за лучший результат (доступно, но не наблюдается).
44     Stardew Valley  GST-000175  Система управления предприятием    UNKNOWN   POSITIVE                                                     Есть несколько процессов, но не подтверждена система их координации на уровне хозяйственной единицы.           Система координации хозяйственных процессов на ферме подтверждена: выделены управляемые процессы и связи между ними.
54     Stardew Valley  GST-001011                   Инвестирование   POSITIVE    UNKNOWN                                                     Есть документированная связь затрат ресурсов на оборудование с последующей производственной отдачей.                                   Вложение средств ради будущего результата не подтверждено; присутствие не определено (null).
```

## Бюджет исследования

```text
                          request_id                        scope  reserved_rub  actual_estimate_rub         status                          created
61232902-bcc0-5d95-a280-276fda1272fd gip_identification_pilot_v01       4.74426             1.665240 USAGE_RECORDED 2026-12-17T06:43:44.353442+00:00
9cabf741-d486-597d-9164-3a4b2c67b605 gip_identification_pilot_v01       4.52859             1.225327 USAGE_RECORDED 2026-12-17T06:44:19.572391+00:00
fc558e67-f2aa-5888-9176-f02f4bb46a18 gip_identification_pilot_v01       4.53774             1.194757 USAGE_RECORDED 2026-12-17T07:04:20.752565+00:00
```

## Выводы

- Сопоставлено 60 аннотаций.
- Совпадение решений: 93.33%.
- Cohen's Kappa: 0.76048.
- Исходные API-ответы сохранены.
- Все локальные преобразования зарегистрированы в журнале восстановления.

## Ограничения исследования

- Сравниваются решения LLM, а не экспертная разметка.
- Исторические ответы проходили неодинаковую процедуру восстановления.
- Серверная версия модели могла измениться.
- Локальное восстановление может влиять на итоговые показатели согласованности.

## Следующие шаги

- Сопоставление исходных ответов до локального восстановления.
- Анализ согласованности решений по критериям.
- Анализ выбранных текстовых свидетельств.
- Формирование итоговых научных выводов.
