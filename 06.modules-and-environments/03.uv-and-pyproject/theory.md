# Проект на uv и pyproject.toml

## Коротко

`uv` заменяет `venv` и `pip` и делает всё намного быстрее:

```bash
uv init --no-package shop   # создать проект
cd shop
uv add rich                 # добавить библиотеку
uv run main.py              # запустить
```

Создавать и включать окружение не нужно: `uv` делает это сам.

## Что создаёт uv init

```text
shop/
├── .gitignore
├── .python-version
├── README.md
├── main.py
└── pyproject.toml
```

- `main.py` — программа;
- `pyproject.toml` — описание проекта;
- `.python-version` — версия Python, например `3.14`.

Если папка ещё не в git, `uv` создаст и репозиторий.

После первого `uv add` или `uv run` появятся ещё двое:

- `.venv/` — окружение, в git не попадает;
- `uv.lock` — точные версии всех библиотек, **хранится в git**.

## pyproject.toml

Это главный файл проекта, аналог `package.json`:

```toml
[project]
name = "shop"
version = "0.1.0"
description = "Учебный магазин"
readme = "README.md"
requires-python = ">=3.14"
dependencies = [
    "rich>=15.0.0",
]
```

Формат называется **TOML**: `[project]` открывает раздел, дальше идут пары
`имя = значение`.

В этом же файле хранят настройки инструментов. Для `ruff` раздел называется
`[tool.ruff]`, и отдельный `ruff.toml` не нужен:

```toml
[tool.ruff]
line-length = 88

[tool.ruff.lint]
extend-select = ["I", "N"]
```

## Основные команды

| Команда                    | Что делает                             | Аналог                  |
| -------------------------- | -------------------------------------- | ----------------------- |
| `uv add rich`              | установить и записать в проект         | `npm install rich`      |
| `uv add --dev pytest`      | библиотека только для разработки       | `npm install -D`        |
| `uv remove rich`           | удалить                                | `npm uninstall`         |
| `uv run main.py`           | запустить в окружении проекта          | —                       |
| `uv sync`                  | привести `.venv` в соответствие с lock | `npm ci`                |
| `uv tree`                  | показать дерево зависимостей           | `npm ls`                |
| `uv lock --upgrade`        | обновить версии в `uv.lock`            | `npm update`            |

Не ставь библиотеки в таком проекте через `pip install`: они не запишутся в
`pyproject.toml` и пропадут при следующем `uv sync`.

### uv run

`uv run` сначала проверяет, что окружение соответствует проекту, а потом
выполняет команду. Так запускают и файлы, и программы:

```bash
uv run main.py
uv run ruff check .
uv run python -m shop.cart
```

Включать окружение через `activate` можно, но не обязательно.

## pyproject.toml и uv.lock

- `pyproject.toml` — что тебе **нужно**: `rich>=15.0.0`. Его правят люди.
- `uv.lock` — что **установлено** на самом деле, до точной версии, включая
  зависимости зависимостей. Его пишет `uv`, руками не меняй.

Благодаря `uv.lock` у всех получаются одинаковые версии. Скачал чужой проект —
выполни `uv sync`, и всё готово.

## Зависимости для разработки

`pytest` и `ruff` нужны тебе, но не самой программе. Они попадают в отдельную
группу:

```toml
[dependency-groups]
dev = [
    "ruff>=0.17.8",
]
```

## Проект-пакет: папка src

Без ключа `--no-package` новые версии `uv` создают другую структуру, **пакет**:

```text
shop/
├── pyproject.toml
└── src/
    └── shop/
        └── __init__.py
```

Код лежит в `src/shop/`, а в `pyproject.toml` есть команда для запуска:

```toml
[project.scripts]
shop = "shop:main"
```

Это значит: команда `shop` вызывает функцию `main` из пакета `shop`. Запускают
её так:

```bash
uv run shop
```

Такой вид нужен для больших программ и библиотек, а для учебных хватит
`--no-package`. Сборку пакетов разберём в разделе 17.

## Скрипт из одного файла

Ради маленького скрипта проект не нужен. `uv` может записать зависимости прямо в
файл:

```bash
uv add --script report.py rich
uv run report.py
```

В начале файла появится комментарий, который `uv` понимает:

```text
# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "rich>=15.0.0",
# ]
# ///
```

## Версии Python

`uv` умеет ставить и сам Python (урок 01/02). Закрепить версию для проекта:

```bash
uv python pin 3.13
```

Команда меняет `.python-version`. Версия должна подходить под `requires-python`.
Если там `>=3.14`, команда выше даст ошибку: сначала поменяй это условие на
`>=3.13`.

## pip или uv

В новых проектах бери `uv`. Но `venv` и `pip` знать нужно: они есть в любом
Python и встретятся в чужих проектах и инструкциях.

## Главное

- `uv init` — создать, `uv add` — добавить, `uv run` — запустить.
- `pyproject.toml` описывает проект, `uv.lock` хранит точные версии.
- Оба файла хранят в git, `.venv` — нет.
- После скачивания проекта — `uv sync`.
- В проекте на `uv` не используй `pip install`.

## Ссылки

- [Проекты в uv](https://docs.astral.sh/uv/guides/projects/)
- [Скрипты в uv](https://docs.astral.sh/uv/guides/scripts/)
- [Описание
  pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
