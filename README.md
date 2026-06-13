# Time App v2.0

Приложение возвращает текущее время в формате UNIX timestamp и метрики запросов.

## API

### GET /time
Возвращает JSON: `{"time": <unix_timestamp>}`
Увеличивает счётчик запросов на 1.

### GET /metrics
Возвращает JSON: `{"count": <number_of_requests_to_time>}`

### GET /health
Health check endpoint.
