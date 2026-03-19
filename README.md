# Итоговое задание — MongoDB Sharded Cluster

## Запуск

### Требования
- Docker & Docker Compose
- Python 3.10+

### Кластер

```bash
# Запуск шардированного кластера
docker compose up -d

# Дождаться инициализации
docker compose logs -f mongo-init

# Проверить статус
docker exec -it mongos mongosh --eval "sh.status()"
```

### Python

```bash
pip3 install -r requirements.txt

# Генерация данных
python3 scripts/generate_data.py

# CLI
python3 -m app.main

# Нагрузочное тестирование
python3 -m loadtest.loadtest

# Графики
python3 -m loadtest.visualize
```
