# Функции: объявление, аргументы, return

## Коротко

Функция — это кусок кода с именем, который можно вызывать много раз:

```python
def add(a, b):
    return a + b


print(add(2, 3))    # 5
print(add(10, 20))  # 30
```

`def` создаёт функцию, `return` возвращает результат. Это аналог `function` в
JavaScript.

## Объявить и вызвать

Код внутри функции не работает, пока её не вызовут **со скобками**:

```python
def greet():
    print("Привет!")


greet()
greet()
```

```text
Привет!
Привет!
```

Объявить функцию нужно **выше** вызова, иначе будет `NameError`. По PEP 8 вокруг
функции оставляют две пустые строки, `ruff format` делает это сам.

Без скобок вызова нет, получается сама функция:

```python
def greet():
    return "Привет!"


print(greet())  # Привет!
func = greet
print(func())   # Привет!
```

## Параметры и аргументы

- **Параметр** — имя в объявлении: `a` и `b`.
- **Аргумент** — значение при вызове: `2` и `3`.

Аргументы передают по порядку или по имени:

```python
def describe(name, age):
    return f"{name}, {age}"


print(describe("Ann", 30))           # Ann, 30
print(describe(age=30, name="Ann"))  # Ann, 30
print(describe("Ann", age=30))       # Ann, 30
```

По имени порядок не важен, а вызов понятнее. Сначала идут аргументы по порядку,
потом именованные.

В JavaScript лишние аргументы пропускаются, а недостающие становятся
`undefined`. В Python будет ошибка:

```python
def add(a, b):
    return a + b


add(2)
```

```text
TypeError: add() missing 1 required positional argument: 'b'
```

## return

`return` делает две вещи: отдаёт значение и **сразу заканчивает** функцию:

```python
def check_age(age):
    if age < 0:
        return "Ошибка"
    if age < 18:
        return "Ребёнок"
    return "Взрослый"


print(check_age(-5))  # Ошибка
print(check_age(30))  # Взрослый
```

`else` здесь не нужен: до следующей строки Python доходит, только если `return`
выше не сработал. Такая проверка плохих случаев в начале избавляет от
вложенности.

### return и print — не одно и то же

`print` показывает значение человеку, `return` отдаёт его программе:

```python
def add_print(a, b):
    print(a + b)


result = add_print(2, 3)
print(result)
```

```text
5
None
```

Функция без `return` возвращает `None`, и посчитать что-то дальше не получится.
Обычно функция возвращает результат, а печатает его тот, кто её вызвал.

### Несколько значений

Через запятую возвращается кортеж, его удобно распаковать:

```python
def min_max(numbers):
    return min(numbers), max(numbers)


low, high = min_max([5, 2, 9])
print(low, high)  # 2 9
```

## Передача списка

Функция получает не копию, а ссылку на тот же объект (урок 04/06). Если изменить
список внутри, он изменится и снаружи:

```python
def add_item(items):
    items.append("новый")


cart = ["хлеб"]
add_item(cart)
print(cart)  # ['хлеб', 'новый']
```

Безопаснее вернуть новый список, не трогая старый:

```python
def with_item(items, item):
    return [*items, item]


cart = ["хлеб"]
print(with_item(cart, "сыр"))  # ['хлеб', 'сыр']
print(cart)                    # ['хлеб']
```

То же самое при записи по индексу: `numbers[i] = ...` кладёт значение в ячейку
**того же** списка, а comprehension только читает его и собирает **новый**:

```python
def add_one_in_place(numbers):
    for i in range(len(numbers)):
        numbers[i] += 1
    return numbers


def add_one(numbers):
    return [n + 1 for n in numbers]


a = [1, 2]
print(add_one_in_place(a), a)  # [2, 3] [2, 3]

b = [1, 2]
print(add_one(b), b)           # [2, 3] [1, 2]
```

`return` не спасает: первая функция возвращает тот же список, который изменила.

`range(len(numbers))` нужен, потому что для записи требуется индекс. В цикле
`for n in numbers` строка `n += 1` список не изменит: `n` — лишь имя для числа.

## Docstring: описание функции

Строка сразу после `def` — описание. Его показывают редактор и `help()`:

```python
def area(width, height):
    """Вернуть площадь прямоугольника."""
    return width * height


print(area.__doc__)  # Вернуть площадь прямоугольника.
```

## Подсказки типов

Можно указать, какие типы функция ждёт и что возвращает:

```python
def repeat(text: str, times: int) -> str:
    return text * times


print(repeat("ab", 3))  # ababab
```

- `text: str` — тип параметра, пишется через двоеточие;
- `-> str` — тип результата, пишется через стрелку после скобок;
- `:` в конце строки, как обычно, открывает тело функции.

Если написать `:` вместо `->`, будет `SyntaxError`.

Когда функция может вернуть разные типы, перечисли их через `|` («или»). Если
она ничего не возвращает, пиши `-> None`:

```python
def find_price(name: str) -> int | str:
    if name == "tea":
        return 50
    return "not found"


def greet(name: str) -> None:
    print(f"Hi, {name}")


print(find_price("tea"))   # 50
print(find_price("milk"))  # not found
greet("Ann")               # Hi, Ann
```

При запуске Python их **не проверяет**, они помогают человеку и редактору.
Подробно — в разделе 12.

## Хорошая функция

- делает **одно** дело;
- названа глаголом: `get_price`, `send_email`, `is_valid`;
- получает данные через параметры, отдаёт через `return`;
- короткая: помещается на экран.

Повторил код второй-третий раз — вынеси его в функцию.

## Главное

- `def` объявляет, скобки вызывают.
- `return` отдаёт значение и заканчивает функцию.
- Без `return` получается `None`.
- Аргументы можно передать по имени.
- Изменяемые аргументы можно случайно испортить.

## Ссылки

- [Учебник:
  функции](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
