#!/bin/bash
set -e

ML_DIR="./app/ml"
PORT=8001

for filepath in "$ML_DIR"/*.json; do
    
    filename=$(basename "$filepath")

    contaiter_name="${filename%.json}"

    echo "Запуск контейнера: $contaiter_name на порту $PORT (file $filename)"

    docker run -d \
        --name "$contaiter_name" \
        -p "$PORT:8000" \
        -e JSON_FILE="$filename" \
        docker-course
    PORT=$((PORT + 1))

done

echo "Все контейнеры запущены:"
docker ps