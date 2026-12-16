# ЛР3 — вариант 15: подсчёт вхождений подстроки

Серверное приложение на Python + FastAPI. Единственный прикладной endpoint:
`POST /api/v1/count-occurrences`.

## Что делает endpoint

Клиент передаёт JSON с двумя строками:

```json
{
  "text": "abababa",
  "pattern": "aba"
}
```

Сервер возвращает:

```json
{
  "count": 3
}
```

Используется алгоритм Кнута — Морриса — Пратта (КМП). Пересекающиеся совпадения учитываются, поиск чувствителен к регистру. Например, для `text="aaaa"` и `pattern="aa"` результат равен `3`.

## Запуск на macOS

```bash
cd ТРПО_ЛР3_вариант15
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app:app --reload
```

Документация API будет доступна по адресу `http://127.0.0.1:8000/docs`.

## Проверка запроса

В другом окне Terminal:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/count-occurrences \
  -H 'Content-Type: application/json' \
  -d '{"text":"abababa","pattern":"aba"}'
```

## Тесты

```bash
pip install -r requirements-dev.txt
pytest -q
```

## Проверка входных данных

- `text` должен быть строкой длиной не более 10 000 символов; пустая исходная строка допустима и даёт 0.
- `pattern` должен быть непустой строкой длиной не более 1 000 символов.
- Отсутствующее поле, неверный тип, пустой образец или превышение длины отклоняются FastAPI/Pydantic с HTTP 422.
- Если образец длиннее исходной строки или не найден, сервер возвращает `{"count": 0}`.

## Git

На macOS вместо Git Bash используется Terminal (zsh) с установленным Git CLI:

```bash
brew install git
git --version
```

Для публикации в собственном публичном репозитории GitHub:

```bash
git init
git add .
git commit -m "Implement variant 15 substring occurrence counter"
git branch -M main
git remote add origin https://github.com/ВАШ_ЛОГИН/ИМЯ_РЕПОЗИТОРИЯ.git
git push -u origin main
```

## PostgreSQL

Установка сервера БД как отдельного требования лабораторной на macOS:

```bash
brew install postgresql
brew services start postgresql
psql --version
```

PostgreSQL не используется непосредственно данным endpoint-ом: задача варианта 15 не требует хранения данных. Сервер БД устанавливается и проверяется отдельно, поскольку это самостоятельный пункт задания.
