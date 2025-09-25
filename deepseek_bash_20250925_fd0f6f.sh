#!/bin/bash
echo "🔄 Updating ShankarAI..."
docker-compose down
docker-compose pull
docker-compose up --build -d
echo "✅ Update completed"