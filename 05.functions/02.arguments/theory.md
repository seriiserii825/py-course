# `*args`, `**kwargs`, значения по умолчанию

## Коротко

```python
def order(item, count=1, *extras, **options):
    print(item, count, extras, options)


order("кофе")
order("кофе", 2, "сахар", "молоко", size="L")
```

```text
кофе 1 () {}
кофе 2 ('сахар', 'молоко') {'size': 'L'}
```

- `count=1` — значение по умолчанию;
- `*extras` — все лишние аргументы по порядку, **кортеж**;
- `**options` — все лишние именованные, **словарь**.

## Значения по умолчанию

Если аргумент не передать, возьмётся значение из объявления:

```python
def greet(name, greeting="Привет"):
    return f"{greeting}, {name}!"


print(greet("Ann"))                    # Привет, Ann!
print(greet("Ann", greeting="Пока"))   # Пока, Ann!
```

Параметры со значением по умолчанию стоят **после** обязательных, иначе будет
`SyntaxError`.

Ты уже пользовался такими параметрами: `print(..., sep=" ", end="\n")`,
`sorted(..., reverse=False)`.

### Ловушка: список по умолчанию

Значение по умолчанию создаётся **один раз**, при объявлении функции, а не при
каждом вызове:

```python
def add_item(item, items=[]):
    items.append(item)
    return items


print(add_item("a"))  # ['a']
print(add_item("b"))  # ['a', 'b']
```

Второй вызов получил тот же список. Правильно ставить `None` и создавать список
внутри:

```python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


print(add_item("a"))  # ['a']
print(add_item("b"))  # ['b']
```

То же относится к `{}` и `set()`. Числа, строки, `True` и `None` безопасны: их
нельзя изменить.

## `*args`: сколько угодно аргументов

```python
def total(*args):
    print(args)
    return sum(args)


print(total(1, 2, 3))
```

```text
(1, 2, 3)
6
```

Важна звёздочка, а имя может быть любым: `*numbers` понятнее, чем `*args`. Это
аналог `...args` в JavaScript.

Параметры после `*args` можно передать только по имени:

```python
def join_words(*words, separator=" "):
    return separator.join(words)


print(join_words("a", "b"))                 # a b
print(join_words("a", "b", separator="-"))  # a-b
```

## `**kwargs`: любые именованные аргументы

```python
def make_user(name, **kwargs):
    return {"name": name, **kwargs}


print(make_user("Ann", age=30))  # {'name': 'Ann', 'age': 30}
```

`kwargs` — обычный словарь, с ним работают `.items()`, `.get()` и `in`.

Не используй `**kwargs` без причины: по объявлению станет непонятно, что функция
принимает, а опечатка в имени не вызовет ошибки.

## Звёздочки при вызове

В **объявлении** звёздочка собирает аргументы, при **вызове** — раскладывает:

```python
def describe(name, age):
    return f"{name}, {age}"


data = ["Ann", 30]
print(describe(*data))  # Ann, 30

user = {"name": "Bob", "age": 25}
print(describe(**user))  # Bob, 25
```

`*data` превращается в `describe("Ann", 30)`, а `**user` — в
`describe(name="Bob", age=25)`. Ключи словаря должны совпадать с именами
параметров.

Удобно для печати списка:

```python
numbers = [1, 2, 3]
print(*numbers)           # 1 2 3
print(*numbers, sep=", ")  # 1, 2, 3
```

Поэтому функцию с `*args` не нужно переделывать, чтобы передать ей список.
Меняется только вызов:

```python
def average(*numbers):
    return sum(numbers) / len(numbers)


scores = [4, 8, 9]
print(average(4, 8, 9))  # 7.0
print(average(*scores))  # 7.0
```

Без звёздочки, `average(scores)`, будет `TypeError`: функция получит один
аргумент — сам список.

## Звёздочки вне функций

Раскладывать можно и внутри скобок нового списка, кортежа, множества или
словаря. Это как `...` в JavaScript:

```python
a = [1, 2]
b = [3, 4]
print([*a, *b, 5])  # [1, 2, 3, 4, 5]

user = {"name": "Ann"}
print({**user, "age": 30})  # {'name': 'Ann', 'age': 30}
```

Слева от `=` звёздочка, наоборот, собирает остаток в список:

```python
first, *rest = [4, 8, 9]
print(first)  # 4
print(rest)   # [8, 9]
```

| Где                        | Что делает   | Пример                  |
| -------------------------- | ------------ | ----------------------- |
| в объявлении функции       | собирает     | `def average(*numbers)` |
| при вызове                 | раскладывает | `average(*scores)`      |
| в скобках `[]`, `()`, `{}` | раскладывает | `[*a, *b]`              |
| слева от `=`               | собирает     | `first, *rest = items`  |

Сама по себе, без скобок, звёздочка не работает: `x = *scores` даст
`SyntaxError`. Раскладывать некуда.

Для словаря `**` раскладывает пары «ключ — значение», а одна `*` — только ключи.

## Только по имени

Одиночная `*` запрещает передавать следующие параметры по порядку:

```python
def send(text, *, urgent=False):
    return f"{text} (срочно: {urgent})"


print(send("Отчёт", urgent=True))  # Отчёт (срочно: True)
send("Отчёт", True)
```

```text
Отчёт (срочно: True)
TypeError: send() takes 1 positional argument but 2 were given
```

Это полезно для флагов: `send("Отчёт", True)` непонятно, а `urgent=True`
читается сразу.

В справке встречается ещё `/`: параметры **до** неё передаются только по
порядку. Например, `len(obj, /)`.

## Порядок в объявлении

```text
def f(обязательные, по_умолчанию=1, *args, только_по_имени, **kwargs)
```

Все виды сразу нужны редко.

## Главное

- Значение по умолчанию создаётся один раз, поэтому не `[]`, а `None`.
- `*args` — кортеж, `**kwargs` — словарь.
- В объявлении звёздочки собирают, при вызове раскладывают.
- В скобках `[*a, *b]` и `{**user}` звёздочки тоже раскладывают.
- После одиночной `*` аргументы передают только по имени.

## Ссылки

- [Учебник: подробнее о
  параметрах](https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions)
