# CharCreator

Сайт для создания дизайна фэнтези-персонажей (одевалка).

## Стек
- Backend: FastAPI + SQLAlchemy + PostgreSQL
- Frontend: Vue.js (в разработке)

## Запуск бэка

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Скопируй .env.example в .env и заполни
cp .env.example .env

# Создай базу
createdb charforge

# Прогони schema.sql (создаёт таблицы и категории)

uvicorn app.main:app --reload