# CharCraft

Итоговая локальная сборка: редизайн Никиты, спрайты Марины и бэкенд FastAPI/PostgreSQL Тимофея с дополнениями для кабинета и библиотеки.

В каталоге 13 прозрачных PNG на холсте 700 × 1024. Тело загружается автоматически. Во вкладках «Волосы», «Лицо», «Верхняя одежда» и «Нижняя одежда» по три варианта. Изображения хранятся внутри проекта.

## 1. Создайте отдельную базу

Понадобятся Node.js 22, Python 3.13 и PostgreSQL 17. Распакуйте ZIP и откройте папку `CharCraft`.

Для production-сборки командой `npm run build` на Windows используйте путь без кириллицы, например `C:\Projects\CharCraft`. Для запуска редактора ниже используется `npm run dev`.

В PostgreSQL подключитесь как администратор к служебной базе `postgres`. Для новой локальной установки стандартный адрес — `127.0.0.1:5432`. Можно открыть SQL Shell (psql) или Query Tool в pgAdmin.

```bash
psql -h 127.0.0.1 -p 5432 -U postgres -d postgres
```

Создайте роль для CharCraft и отдельную базу. Замените `REPLACE_WITH_PASSWORD` на собственный пароль из букв и цифр. В pgAdmin выполните команды по отдельности.

```sql
CREATE ROLE charcraft_final LOGIN PASSWORD 'REPLACE_WITH_PASSWORD';
CREATE DATABASE charcraft_final OWNER charcraft_final;
```

Если эти роль и база уже созданы для этой сборки, используйте их с действующим паролем. Если нужна чистая база и это имя уже занято, выберите другое и укажите его в `DATABASE_URL`. Для этого каталога используйте новую базу. В ней ID предметов назначаются при импорте. Аккаунты и персонажи других сборок хранятся в своих базах.

## 2. Установите зависимости и настройте API

Из папки `CharCraft`, в первом терминале.

### Windows PowerShell

```powershell
cd backend
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
```

Если Python 3.13 доступен командой `python`, можно использовать `python -m venv .venv`.

### macOS или Linux

```bash
cd backend
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
.venv/bin/python -c "import secrets; print(secrets.token_hex(32))"
```

Откройте `backend/.env`. Впишите пароль роли в `DATABASE_URL`, а сгенерированную строку в `SECRET_KEY`. Если PostgreSQL слушает другой порт, замените `5432` в URL. Оставьте драйвер `postgresql+psycopg2`. При использовании пароля со спецсимволами закодируйте пароль для URL.

## 3. Импортируйте каталог и запустите API

Из папки `backend` выполните команды для своей системы.

Windows:

```powershell
.\.venv\Scripts\python.exe seed_from_json.py catalogs/marina.json
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8002
```

macOS или Linux:

```bash
.venv/bin/python seed_from_json.py catalogs/marina.json
.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8002
```

Импортёр создаст таблицы и на пустой базе добавит 13 записей. Повторный запуск пропускает уже импортированные записи. [Каталог API](http://127.0.0.1:8002/items) должен вернуть 13 предметов. [Документация API](http://127.0.0.1:8002/docs) доступна после запуска.

## 4. Запустите фронтенд

Из папки `CharCraft`, во втором терминале.

Windows:

```powershell
cd frontend
Copy-Item .env.example .env
npm.cmd ci
npm.cmd run dev -- --host 127.0.0.1 --port 5173
```

macOS или Linux:

```bash
cd frontend
cp .env.example .env
npm ci
npm run dev -- --host 127.0.0.1 --port 5173
```

Откройте [http://localhost:5173/char](http://localhost:5173/char). Используйте именно `localhost`, если старая версия открыта на `127.0.0.1`, чтобы браузер хранил их сессии отдельно. Для сохранения зарегистрируйте аккаунт в этой базе. Выберите детали из четырёх категорий, задайте имя и проверьте, что образ снова открывается из библиотеки. Держите оба терминала открытыми. Для остановки нажмите `Ctrl+C` в каждом.

## Повторный запуск и новые рисунки

Запустите PostgreSQL, API и фронтенд теми же командами. Устанавливать зависимости, создавать базу и копировать `.env.example` повторно не нужно. Чтобы сохранить аккаунты, персонажей и сессии, используйте ту же базу и тот же `SECRET_KEY`.

Новые PNG положите в `frontend/public/sprites/marina/`, добавьте их адреса в `backend/catalogs/marina.json` под кодом категории и повторите импорт. Основные коды: `hair` для волос, `face` для цельного лица, `outerwear` для верхней и `bottom` для нижней одежды. Для отдельных деталей лица поддерживаются `eyes`, `eyebrows`, `nose`, `mouth` и `ears`. Итоговый каталог использует группу `both` и общую базовую модель `body`.

Сравнение с GitHub Тимофея и перечень доработок находятся в `CHANGES-FOR-TIMOFEY.md`.

## Скриншоты

- [Главная страница](docs/screenshots/01-home.png)
- [Регистрация](docs/screenshots/02-registration.png)
- [Личный кабинет](docs/screenshots/03-account.png)
- [Пустой редактор](docs/screenshots/04-editor-empty.png)
- [Редактор с персонажем](docs/screenshots/05-editor-character.png)
- [Список персонажей](docs/screenshots/06-character-library.png)
