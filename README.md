# Task Manager (Flask)

Small demo Task Manager built with Flask, Flask-SQLAlchemy and Flask-Login.

Prerequisites
- Python 3.10+ (your configured interpreter works)
- Recommended: a virtual environment

Setup
1. Create and activate a venv (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run the app (development)

```powershell
python app.py
```

The app will run on http://127.0.0.1:5000 by default.

API Endpoints
- `GET /api/tasks` — list tasks (public)
- `POST /api/tasks` — create task (requires auth)
- `GET /api/tasks/<id>` — get single task
- `PUT /api/tasks/<id>` — update task (requires auth)
- `DELETE /api/tasks/<id>` — delete task (requires auth)

Auth
- Register: `POST /register` with JSON `{ "username": "user", "password": "pw" }`
- Login: `POST /login` same JSON shape
- Logout: `POST /logout`

Testing

Run the test suite with pytest:

```powershell
python -m pytest -q
```

Notes
- Persistence: SQLite database at `app.db` by default; tests use in-memory DB.
- Dev secret key is `dev` in `app/__init__.py` — rotate for production.
- Frontend: `app/templates/index.html` contains a small JS UI that uses the API endpoints and inline login/register.

Next steps you might want:
- Add nicer CSS (see `app/static/style.css`)
- Add Alembic migrations
- Dockerize for quick local demos

## Docker (quick demo)

Build and run with Docker:

```bash
docker build -t task-manager .
docker run -p 5000:5000 task-manager
```

Or with docker-compose (recommended for development):

```bash
docker compose up --build
```

Files added: `Dockerfile`, `docker-compose.yml`, `.dockerignore`.

## Local PR helper

A helper script is included to prepare, commit, push, and optionally create a GitHub PR locally:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\scripts\create_pr.ps1 -CreatePR
```

This requires local `git` and optionally `gh` if you want automatic PR creation.

# AI Code Assistant Agent Roadmap

## Цель

Превратить обычный:

```text
User
 ↓
LLM
 ↓
Answer
```

```text
User
 ↓
Planner
 ↓
Todo List
 ↓
Architecture
 ↓
Implementation
 ↓
Answer
```

Чтобы модель выглядела как:

* Cursor Agent
* Devin
* SWE-Agent

---

# Текущий статус

Сейчас:

```text
✅ Flask
✅ Ollama
✅ Qwen3:8B
✅ Chat UI
✅ Планирование (Goal/Todo/Architecture)
⬜ Генерация по шагам
⬜ Настоящий агентный цикл
⬜ Работа с файлами
⬜ Память
```

---

# Этап 1. Planner

## Что делает

Пользователь пишет:

```text
Build task manager
```

Модель отвечает:

```text
Goal
Todo List
Architecture
Folder Structure
```

## Реализация

Первый запрос к Ollama:

```python
plan_prompt = f"""
Create:

1. Goal
2. Todo List
3. Architecture
4. Folder Structure

Task:

{user_message}
"""
```

---

# Этап 2. Executor

После получения плана.

Для каждого пункта Todo:

```text
Implement Task 1
```

Новый запрос:

```python
implementation_prompt = f"""
Plan:

{plan}

Implement only Task 1.
"""
```

---

# Этап 3. Progress UI

Показать пользователю:

```text
Thinking...

✅ Create Database
✅ Create Auth
⬜ Create Dashboard
⬜ Create API
```

Это создаёт ощущение "мышления".

---

# Этап 4. Memory

Сохранять:

```python
project_memory = {
    "goal": "...",
    "architecture": "...",
    "files": [...]
}
```

Чтобы модель помнила проект.

---

# Этап 5. File Reader

Добавить функции:

```python
list_files()
read_file()
```

Пример:

```text
Read app.py
```

Модель получает файл и анализирует его.

---

# Этап 6. File Writer

Добавить:

```python
write_file()
```

Тогда модель сможет:

```text
Создать auth.py
Изменить app.py
Создать README.md
```

---

# Этап 7. Agent Loop

Главная цель.

Вместо:

```text
1 запрос
↓
1 ответ
```

делаем:

```text
Plan
↓
Action
↓
Result
↓
New Action
↓
Result
↓
Final Answer
```

Псевдокод:

```python
while not task_finished:

    action = llm(context)

    result = execute(action)

    context += result
```

---

# Конечный результат

Получается:

```text
User:
Build CRM

Agent:
✅ Create Architecture
✅ Create Database
✅ Create API
✅ Create Frontend
✅ Generate README
✅ Generate Docker
✅ Generate Tests

Project Ready
```

---

# Что делать прямо сейчас

Следующий шаг для тебя:

```text
1. Сделать Planner
2. Добавить Executor
3. Показывать Todo List в UI
```
