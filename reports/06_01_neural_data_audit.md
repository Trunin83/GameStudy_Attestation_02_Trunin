# GameStudy — Аудит данных нейросетевого эксперимента

Дата формирования: 2026-12-17T05:55:05.286716+00:00

## Цель исследования

Проверка полноты, целостности и воспроизводимости исходных данных для нейросетевого семантического поиска игровых сущностей.

## Общие характеристики данных

```json
{
  "games": 3,
  "documents": 6,
  "entities": 1423,
  "taxonomy_classes": 10,
  "pilot_entities": 120,
  "definitions_available": 1415,
  "chunks": 28
}
```

## Структура текстового корпуса

```text
 app_id              name  corpus_id  chars  words
 413150    Stardew Valley    A_SHORT    240     43
 413150    Stardew Valley B_EXTENDED   3750    623
    570            Dota 2    A_SHORT    319     57
    570            Dota 2 B_EXTENDED   1402    241
 394360 Hearts of Iron IV    A_SHORT    221     40
 394360 Hearts of Iron IV B_EXTENDED   1370    225
```

## Сравнение объёмов текстовых корпусов

```text
corpus_id          A_SHORT  B_EXTENDED  growth_ratio
name                                                
Dota 2                  57         241         4.228
Hearts of Iron IV       40         225         5.625
Stardew Valley          43         623        14.488
```

## Распределение сущностей по классам

```text
class_id
GM    254
GD    155
PE    149
GE    142
PT    127
TS    125
GI    124
DY    123
DP    120
GS    104
```

## Результаты фрагментации

```text
 app_id         game_name  corpus_id  chunks  mean_chunk_words
    570            Dota 2    A_SHORT       1            57.000
    570            Dota 2 B_EXTENDED       6            52.667
 394360 Hearts of Iron IV    A_SHORT       1            40.000
 394360 Hearts of Iron IV B_EXTENDED       5            57.000
 413150    Stardew Valley    A_SHORT       1            43.000
 413150    Stardew Valley B_EXTENDED      14            58.429
```

## Историческая конфигурация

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

## Конфигурация нейросети

```json
{
  "model": "intfloat/multilingual-e5-small",
  "device": "cpu",
  "embedding_dimension": 384,
  "max_sequence_length": 512,
  "sentence_transformers_version": "6.3.0",
  "torch_version": "2.15.0+cpu",
  "cuda_available": false
}
```

## Проверка контрольных сумм

```json
{
  "corpus_hashes_match": true,
  "chunks_hashes_match": true
}
```

## Выводы

- Исходные текстовые данные успешно загружены.
- Каталог содержит 1423 игровые сущности, включая 120 пилотных сущностей Codebook.
- Воспроизведена историческая фрагментация текстового корпуса.
- Сформировано 28 текстовых фрагментов.
- Нейросетевая модель Multilingual E5 Small успешно инициализирована.

## Ограничения исследования

- Исследовательская выборка ограничена тремя компьютерными играми.
- Используются текстовые описания Steam, не содержащие исчерпывающей информации об игровых механиках.
- Нейронная сеть применяется в режиме inference без дополнительного обучения весов.
- Вычисления выполняются на CPU.

## Следующие шаги

- Формирование нейросетевых эмбеддингов.
- Сравнение повторно рассчитанных и исторических векторов.
- Воспроизведение семантического поиска.
