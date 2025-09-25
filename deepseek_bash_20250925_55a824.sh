#!/bin/bash

echo "🚀 Starting ShankarAI Deployment..."
echo "======================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker is not installed. Please install Docker first.${NC}"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}❌ Docker Compose is not installed. Please install Docker Compose first.${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Docker and Docker Compose are installed${NC}"

# Create necessary directories
echo -e "${YELLOW}📁 Creating necessary directories...${NC}"
mkdir -p data/postgres data/redis mlruns logs

# Set environment variables
export DB_PASSWORD="Ekaa@021123"
export GRAFANA_PASSWORD="Ekaa@021123"

# Build and start services
echo -e "${YELLOW}🐳 Building and starting Docker containers...${NC}"
docker-compose down  # Stop any existing containers
docker-compose up --build -d

# Wait for services to start
echo -e "${YELLOW}⏳ Waiting for services to start...${NC}"
sleep 30

# Check if services are running
echo -e "${YELLOW}🔍 Checking service status...${NC}"

services=("api" "postgres" "redis" "rag" "mlflow" "grafana")
all_healthy=true

for service in "${services[@]}"; do
    if docker-compose ps | grep -q "$service.*Up"; then
        echo -e "${GREEN}✅ $service is running${NC}"
    else
        echo -e "${RED}❌ $service is not running${NC}"
        all_healthy=false
    fi
done

if [ "$all_healthy" = true ]; then
    echo -e "${GREEN}🎉 ShankarAI deployment completed successfully!${NC}"
    echo ""
    echo -e "${YELLOW}📊 Services Overview:${NC}"
    echo -e "  API Server:    ${GREEN}http://localhost:8000${NC}"
    echo -e "  API Docs:      ${GREEN}http://localhost:8000/api/docs${NC}"
    echo -e "  RAG Service:   ${GREEN}http://localhost:9000${NC}"
    echo -e "  MLflow:        ${GREEN}http://localhost:5000${NC}"
    echo -e "  Grafana:       ${GREEN}http://localhost:3000${NC}"
    echo -e "  Dashboard:     ${GREEN}http://localhost:8000/dashboard${NC}"
    echo -e "  Landing Page:  ${GREEN}http://localhost:8000/landing${NC}"
    echo ""
    echo -e "${YELLOW}🔑 Default Credentials:${NC}"
    echo -e "  Database:      admin / Ekaa@021123"
    echo -e "  Grafana:       admin / Ekaa@021123"
    echo ""
    echo -e "${YELLOW}📝 Next Steps:${NC}"
    echo -e "  1. Access the dashboard at http://localhost:8000/dashboard"
    echo -e "  2. Check API documentation at http://localhost:8000/api/docs"
    echo -e "  3. Monitor system metrics at http://localhost:3000"
    echo ""
    echo -e "${GREEN}✨ ShankarAI is ready to use!${NC}"
else
    echo -e "${RED}❌ Some services failed to start. Check logs with: docker-compose logs${NC}"
fi