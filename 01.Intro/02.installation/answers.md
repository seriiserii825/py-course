# Ответы: установка Python

Номера совпадают с заданиями в [practice.md](practice.md). Версии и пути у тебя
могут немного отличаться.

## 1. Найди свой Python

```bash
which python
python -c "import sys; print(sys.executable)"
```

Обе команды покажут `/usr/bin/python`.

Стрелки `->` — это символические ссылки: `python` ведёт на `python3`, а
`python3` — на `python3.14`. То есть все три имени запускают одну программу.

## 2. Разбери PATH

```bash
echo $PATH
```

Нужная папка — `/usr/bin`.

Запустится файл из `~/.local/bin`: терминал берёт первый найденный.

## 3. Увидь защиту системы

Ошибка называется `externally-managed-environment`. Системными файлами Python
управляет `pacman`. Если `pip` изменит их, могут сломаться программы, которые
работают на системном Python.

## 4. Поставь вторую версию

```bash
uv python list
uv python install 3.13
uv python list --only-installed
```

Версия 3.13 лежит в `~/.local/share/uv/python`, системная — в `/usr/bin`.

## 5. Один файл, две версии

```bash
python version.py
uv run --python 3.13 version.py
```

Первая команда покажет 3.14 и `/usr/bin/python`, вторая — 3.13 и путь внутри
`~/.local/share/uv/python`.

Обычная команда `python` не изменилась:

```bash
python --version
```

## 6. Что пошло не так?

Всё в порядке. `uv` не подменяет команду `python`, она по-прежнему запускает
системную версию. Чтобы использовать 3.13, нужно написать:

```bash
uv run --python 3.13 main.py
```

## 7. Убери за собой

```bash
uv python uninstall 3.13
uv python list --only-installed
```

## Проверь себя

- Системный Python нужен другим программам, без него они перестанут работать.
- Терминал идёт по папкам из `PATH` слева направо и запускает первый найденный
  `python`.
- `externally-managed-environment` — защита: библиотеки в системный Python
  ставит `pacman`, а не `pip`.
- `uv` скачивает готовые версии и управляет ещё и библиотеками. `pyenv` обычно
  собирает Python из исходников и управляет только версиями.
- Нет: буква `a` означает предварительную версию (alpha).
