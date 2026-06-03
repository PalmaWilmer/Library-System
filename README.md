# Sistema de Gestión de Biblioteca

Sistema completo de gestión de biblioteca desarrollado con arquitectura de microservicios usando FastAPI, React y PostgreSQL, todo dockerizado.

## Requisitos
- Docker y Docker Compose
- Node.js (para desarrollo local del frontend)
- Python 3.10+ (para desarrollo local de microservicios)

## Estructura
- `backend/`: Microservicios FastAPI.
  - `auth-service`
  - `catalog-service`
  - `loan-service`
  - `notification-service`
  - `report-service`
- `frontend/`: Aplicación React + Vite + Tailwind CSS.
- `database/`: Scripts de inicialización de la BD.

## Cómo ejecutar

1. Clona el repositorio.
2. Copia `.env.example` a `.env`:
   ```bash
   cp .env.example .env
   ```
3. Ejecuta Docker Compose:
   ```bash
   docker-compose up --build -d
   ```
4. El frontend estará disponible en `http://localhost:5173`.
5. Los Swagger UI de los microservicios estarán disponibles en:
   - Auth: `http://localhost:8001/docs`
   - Catalog: `http://localhost:8002/docs`
   - Loan: `http://localhost:8003/docs`
   - Notification: `http://localhost:8004/docs`
   - Report: `http://localhost:8005/docs`
