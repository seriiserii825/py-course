# Модули, пакеты, import, `__name__`

## Коротко

**Модуль** — это файл `.py`. `import` подключает его к другому файлу:

```python
# prices.py
TAX = 20


def with_tax(price):
    return price * (100 + TAX) / 100
```

```python
# main.py
import prices

print(prices.with_tax(100))  # 120.0
print(prices.TAX)            # 20
```

Оба файла лежат в одной папке. Имя модуля пишут **без** `.py`. Слово `export`,
как в JavaScript, не нужно: доступно всё, что есть в модуле.

## Способы импорта

| Запись                          | Как вызывать      |
| ------------------------------- | ----------------- |
| `import math`                   | `math.sqrt(9)`    |
| `import math as m`              | `m.sqrt(9)`       |
| `from math import sqrt`         | `sqrt(9)`         |
| `from math import sqrt as root` | `root(9)`         |

```python
import math
from math import ceil, sqrt

print(math.floor(4.9))  # 4
print(sqrt(9))          # 3.0
print(ceil(4.1))        # 5
```

`import math` удобен, когда по коду важно видеть, откуда функция.
`from ... import` короче.

Не пиши `from math import *`: он приносит все имена сразу, и непонятно, откуда
что взялось. Кроме того, можно незаметно перезаписать своё.

### Порядок импортов

Импорты пишут в начале файла тремя группами через пустую строку: стандартная
библиотека, установленные библиотеки, свои модули:

```text
import json
import math

import httpx

import prices
```

`ruff` сортирует их сам, если включить группу правил `I` в `extend-select` (урок
01/04).

## Что происходит при импорте

Python **выполняет** весь файл модуля сверху вниз, но только один раз за запуск.
Повторный `import` берёт готовое:

```python
# noisy.py
print("Модуль загружен")
VALUE = 5
```

```python
import noisy
import noisy

print(noisy.VALUE)
```

```text
Модуль загружен
5
```

Рядом появляется папка `__pycache__` с байт-кодом (урок 01/01). Её можно
удалять, а в git добавлять не нужно.

## `if __name__ == "__main__"`

Раз импорт выполняет файл целиком, проверочный код сработает и при импорте.
Чтобы этого не было, его помещают под условие:

```python
# greeting.py
def greet(name):
    return f"Привет, {name}!"


if __name__ == "__main__":
    print(greet("тест"))  # Привет, тест!
```

`__name__` — переменная, которую Python создаёт сам:

- файл запустили: `python greeting.py` — в ней `"__main__"`;
- файл импортировали — в ней имя модуля, `"greeting"`.

```python
import greeting

print(greeting.__name__)      # greeting
print(greeting.greet("Ann"))  # Привет, Ann!
```

Строка `Привет, тест!` не появилась: условие ложно.

В программах обычно делают функцию `main`:

```python
def main():
    print("Программа запущена")


if __name__ == "__main__":
    main()
```

```text
Программа запущена
```

## Пакет: папка с модулями

**Пакет** — это папка, в которой лежат модули:

```text
project/
├── main.py
└── shop/
    ├── __init__.py
    ├── cart.py
    └── prices.py
```

`__init__.py` выполняется при импорте пакета. Часто он пустой и просто
показывает, что папка — пакет. Путь пишут через точку:

```python
# shop/__init__.py
```

```python
# shop/prices.py
def discount(price, percent):
    return price * (100 - percent) / 100
```

```python
from shop.prices import discount

print(discount(200, 10))  # 180.0
```

### Импорт внутри пакета

Модули одного пакета подключают друг друга по полному пути или через точку, «из
этой же папки»:

```text
from shop.prices import discount
from .prices import discount
```

Файл с точкой в импорте нельзя запустить как `python shop/cart.py`, будет
`ImportError: attempted relative import with no known parent package`. Запускай
из папки `project` как модуль:

```bash
python -m shop.cart
```

### Короткий импорт

В `__init__.py` можно вынести главное, чтобы не писать длинный путь:

```python
# store/items.py
def get_items():
    return ["хлеб", "сыр"]
```

```python
# store/__init__.py
from store.items import get_items
```

```python
from store import get_items

print(get_items())  # ['хлеб', 'сыр']
```

## Где Python ищет модули

1. Среди встроенных модулей, которые вшиты в сам Python, например `sys`.
2. В папке запущенного файла.
3. В стандартной библиотеке: `json`, `random`.
4. Среди установленных библиотек.

Весь список путей лежит в `sys.path`. Папка файла идёт раньше стандартной
библиотеки, поэтому твой `decimal.py` закрывает настоящий `decimal`.

## Частые ошибки

| Ошибка                              | Причина                                     |
| ----------------------------------- | ------------------------------------------- |
| `ModuleNotFoundError`               | опечатка, другая папка или нет библиотеки   |
| `ImportError: cannot import name`   | в модуле нет такого имени                   |
| `ImportError`, хотя имя в модуле есть | два модуля импортируют друг друга         |

Последнее — **циклический импорт**: `a` подключает `b`, а `b` подключает `a`.
Когда `b` просит имя, файл `a` ещё не выполнен до конца, и имени пока нет.
Иногда Python пишет об этом прямо: `partially initialized module`. Вынеси общее
в третий модуль.

## Приватные имена

Имя с `_` в начале означает «внутреннее, снаружи не используй»: `_check_price`.
Это договорённость, Python не запрещает доступ.

## Главное

- Модуль — файл, пакет — папка с модулями.
- Импорт выполняет файл целиком, но один раз.
- Код для запуска помещают под `if __name__ == "__main__":`.
- Не называй файлы именами стандартных модулей.
- Модуль внутри пакета запускают через `python -m`.

## Ссылки

- [Учебник: модули](https://docs.python.org/3/tutorial/modules.html)
- [Список стандартных модулей](https://docs.python.org/3/library/index.html)
