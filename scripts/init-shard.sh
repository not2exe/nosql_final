#!/bin/bash
set -e

echo "=== Настройка шардов и инициализация БД ==="

echo "Добавление шардов..."
mongosh --host mongos --port 27017 --eval '
sh.addShard("shard1RS/shard1:27018");
sh.addShard("shard2RS/shard2:27018");
'
echo "Шарды добавлены."

sleep 5

echo "Инициализация базы данных university..."
mongosh --host mongos --port 27017 /scripts/init-shard.js

echo "=== Кластер успешно инициализирован ==="
