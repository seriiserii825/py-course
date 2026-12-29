# lambda, map, filter, sorted

## Коротко

Функцию можно передать в другую функцию, как число или строку:

```python
words = ["банан", "кот", "арбузы"]
print(sorted(words, key=len))  # ['кот', 'банан', 'арбузы']
```

`sorted` вызвал `len` для каждого слова и отсортировал по результату. Скобок
после `len` нет: передаём саму функцию, а не результат.

## lambda: маленькая функция без имени

```python
double = lambda x: x * 2
print(double(5))  # 10
```

Это то же самое, что:

```python
def double(x):
    return x * 2


print(double(5))  # 10
```

`lambda параметры: выражение` — аналог стрелочной функции `x => x * 2`. Внутри
может быть только **одно выражение**, `return` не пишут.

Давать `lambda` имя, как в первом примере, не принято: для этого есть `def`. Её
место — прямо в вызове другой функции.

## sorted с key

`key` — функция, которая для каждого элемента говорит, **по чему** сортировать:

```python
users = [
    {"name": "Bob", "age": 25},
    {"name": "Ann", "age": 30},
    {"name": "Kate", "age": 20},
]
by_age = sorted(users, key=lambda user: user["age"])
print([user["name"] for user in by_age])  # ['Kate', 'Bob', 'Ann']
```

По убыванию — `reverse=True`:

```python
points = [("Ann", 70), ("Bob", 95)]
print(sorted(points, key=lambda p: p[1], reverse=True))
```

```text
[('Bob', 95), ('Ann', 70)]
```

### По нескольким признакам

`key` возвращает кортеж. Минус перед числом меняет порядок только для него:

```python
points = [("Kate", 70), ("Bob", 95), ("Ann", 70)]
result = sorted(points, key=lambda p: (-p[1], p[0]))
print(result)  # [('Bob', 95), ('Ann', 70), ('Kate', 70)]
```

Сначала больший балл, при равенстве — имя по алфавиту.

### Где ещё есть key

`key` принимают `min`, `max` и метод списка `.sort()`:

```python
words = ["банан", "кот", "арбузы"]
print(max(words, key=len))  # арбузы

prices = {"хлеб": 12, "сыр": 90}
print(max(prices, key=prices.get))  # сыр
```

Последний пример находит **ключ** с наибольшим значением: словарь перебирает
ключи, а `prices.get` даёт цену каждого.

Без учёта больших букв сортируют так:

```python
print(sorted(["b", "A", "c"], key=str.lower))  # ['A', 'b', 'c']
```

`str.lower` — тот же метод `lower`, но взятый у самого типа.

## map: применить ко всем

```python
numbers = ["1", "2", "3"]
print(list(map(int, numbers)))              # [1, 2, 3]
print(list(map(lambda x: x * 2, [1, 2])))   # [2, 4]
```

Сначала идёт функция, потом данные, а не `arr.map(fn)`, как в JavaScript.

## filter: отобрать

```python
numbers = [5, -3, 8]
print(list(filter(lambda x: x > 0, numbers)))  # [5, 8]
```

## Зачем list()

`map` и `filter` возвращают не список, а **итератор**: значения считаются по
одному, когда их попросят. Пройти по нему можно только один раз:

```python
result = map(int, ["1", "2"])
print(list(result))  # [1, 2]
print(list(result))  # []
```

`sorted` сразу возвращает список.

## map и filter или comprehension

В Python чаще пишут comprehension, он читается проще:

```python
numbers = [5, -3, 8]
print(list(map(lambda x: x * 2, filter(lambda x: x > 0, numbers))))
print([x * 2 for x in numbers if x > 0])
```

```text
[10, 16]
[10, 16]
```

`map` удобен, когда функция уже готова: `map(int, parts)`.

## Свои функции с функцией внутри

```python
def apply_twice(func, value):
    return func(func(value))


print(apply_twice(lambda x: x + 3, 10))  # 16
```

Функция, которая принимает или возвращает другую функцию, называется **функцией
высшего порядка**.

Функции можно хранить и в словаре, это заменяет длинный `if`:

```python
operations = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
}
print(operations["+"](2, 3))  # 5
```

## Главное

- `lambda x: x * 2` — функция из одного выражения.
- `key` говорит, по чему сортировать или искать максимум.
- Несколько признаков — кортеж в `key`.
- `map` и `filter` дают итератор, для списка нужен `list()`.
- Чаще всего вместо них лучше comprehension.

## Ссылки

- [Как сортировать](https://docs.python.org/3/howto/sorting.html)
