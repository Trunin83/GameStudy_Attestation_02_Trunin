# GameStudy — Повторный онлайн-эксперимент LLM-идентификации V02

Дата формирования: 2026-12-17T06:47:02.255786+00:00

## Цель исследования

Повторное выполнение исторических запросов DeepSeek и проверка сопоставимости условий онлайн-эксперимента.

## Конфигурация эксперимента

```json
{
  "experiment_id": "LLM-02",
  "experiment_type": "historical_request_reproduction",
  "created_at": "2026-12-17T06:43:03.742804+00:00",
  "model_id": "deepseek-flash",
  "documented_model_version": "DeepSeek-V4.1-Flash-1214",
  "thinking": "disabled",
  "response_format": "json_object",
  "max_output_tokens": 14000,
  "automatic_retries": 0,
  "timeout_seconds": 180,
  "prices": {
    "input_cache_hit": 0.006,
    "input_cache_miss": 0.3,
    "output": 1.2
  },
  "pricing_mode": "peak_conservative_estimate",
  "usd_rub_rate": 100,
  "project_limit_rub": 100,
  "scope_limit_rub": 30
}
```

## Результаты онлайн-запросов

```text
 app_id         game_name                               run_id requested_model  raw_response_available  parsed_response_available  validated_response_available   actual_model  elapsed_seconds  cache_hit_tokens  cache_information_available  cache_miss_tokens  completion_tokens  estimated_cost_rub  estimated_cost_usd  prompt_tokens  total_tokens finish_reason
 413150    Stardew Valley 61232902-bcc0-5d95-a280-276fda1272fd  deepseek-flash                    True                       True                         False deepseek-flash           26.469                 0                         True              18692               9204            1.665240            0.016652          18692         27896          stop
 394360 Hearts of Iron IV 9cabf741-d486-597d-9164-3a4b2c67b605  deepseek-flash                    True                       True                         False deepseek-flash           16.563               512                         True              15950               6221            1.225327            0.012253          16462         22683          stop
```

## Сопоставление отправленных запросов

```text
 app_id         game_name  messages_match  model_id_match  max_output_tokens_match  original_sha256_match
 413150    Stardew Valley            True            True                     True                   True
 394360 Hearts of Iron IV            True            True                     True                   True
```

## Состояние бюджетного реестра

```text
                          request_id                        scope  reserved_rub  actual_estimate_rub         status                          created
61232902-bcc0-5d95-a280-276fda1272fd gip_identification_pilot_v01       4.74426             1.665240 USAGE_RECORDED 2026-12-17T06:43:44.353442+00:00
9cabf741-d486-597d-9164-3a4b2c67b605 gip_identification_pilot_v01       4.52859             1.225327 USAGE_RECORDED 2026-12-17T06:44:19.572391+00:00
```

## Сводные показатели

```json
{
  "registered_runs": 2,
  "raw_responses": 2,
  "validated_responses": 0,
  "prompt_tokens": 35154.0,
  "completion_tokens": 15425.0,
  "conservative_estimated_cost_rub": 2.8905672
}
```

## Выводы

- Проведён аудит повторного онлайн-эксперимента.
- Зафиксированы параметры запросов и полученных ответов.
- Выполнено сопоставление исторических и повторно отправленных сообщений.
- Результаты требуют последующего содержательного анализа.

## Ограничения исследования

- Серверная версия модели могла измениться между экспериментами.
- Генеративная модель не гарантирует детерминированность ответов.
- Расходы рассчитаны консервативно по тарифам Peak.
- Структурная валидация не заменяет экспертную проверку игровых сущностей.

## Следующие шаги

- Анализ структурной корректности ответов.
- Локальное восстановление ответов при наличии технических ошибок.
- Сопоставление Presence и решений по критериям.
- Расчёт Cohen's Kappa.
- Сравнение выбранных свидетельств.
