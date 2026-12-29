# Comprehensions

## Коротко

**Comprehension** («генератор списка», «списковое включение») создаёт список из
другого набора одной строкой:

```python
numbers = [1, 2, 3]
squares = [n ** 2 for n in numbers]
print(squares)  # [1, 4, 9]
```

То же самое обычным циклом:

```python
numbers = [1, 2, 3]
squares = []
for n in numbers:
    squares.append(n ** 2)
print(squares)  # [1, 4, 9]
```

## Как читать

```text
[ n ** 2      for n in numbers ]
  что взять   откуда
```

Начинай с `for`: «для каждого `n` из `numbers` возьми `n ** 2`». В JavaScript
это `numbers.map(n => n ** 2)`.

```python
names = ["ann", "bob"]
print([name.upper() for name in names])  # ['ANN', 'BOB']
print([len(name) for name in names])     # [3, 3]
print([int(x) for x in "1 2 3".split()])  # [1, 2, 3]
```

Последний пример — удобный способ превратить строку с числами в список чисел.

## Фильтр: if в конце

`if` в конце отбирает элементы, как `filter` в JavaScript:

```python
numbers = [5, -3, 8, -1]
print([n for n in numbers if n > 0])       # [5, 8]
print([n * 10 for n in numbers if n > 0])  # [50, 80]
```

## Выбор: if-else в начале

Если нужно не отобрать, а **заменить** часть значений, условие пишут в начале и
обязательно с `else`:

```python
numbers = [5, -3, 8]
print([n if n > 0 else 0 for n in numbers])  # [5, 0, 8]
```

| Место                        | Что делает                           |
| ---------------------------- | ------------------------------------ |
| `[... for n in x if n > 0]`  | берёт только подходящие              |
| `[a if n > 0 else b for ...]` | берёт все, но значение выбирает     |

## Словари и множества

В фигурных скобках с двоеточием получается словарь:

```python
names = ["Ann", "Kate"]
print({name: len(name) for name in names})  # {'Ann': 3, 'Kate': 4}

prices = {"хлеб": 12, "сыр": 90}
print({k: v for k, v in prices.items() if v < 50})  # {'хлеб': 12}
```

Без двоеточия — множество:

```python
words = ["кот", "кит", "арбуз"]
print({len(word) for word in words} == {3, 5})  # True
```

## Без скобок: внутри функций

`sum`, `max`, `any`, `all` принимают такое выражение без квадратных скобок.
Список при этом не создаётся, значения считаются по одному:

```python
prices = [10, 25, 5]
print(sum(p * 2 for p in prices))      # 80
print(any(p > 20 for p in prices))     # True
print(all(p > 20 for p in prices))     # False
```

- `any` — истина, если подходит **хотя бы одно**;
- `all` — истина, если подходят **все**.

Это называется generator expression, подробно генераторы разберём в разделе 12.

## Два цикла

Циклы читаются слева направо, как вложенные сверху вниз:

```python
table = [[1, 2], [3, 4]]
print([n for row in table for n in row])  # [1, 2, 3, 4]
```

```python
table = [[1, 2], [3, 4]]
result = []
for row in table:
    for n in row:
        result.append(n)
print(result)  # [1, 2, 3, 4]
```

Чтобы создать таблицу, вкладывают один comprehension в другой:

```python
print([[0 for _ in range(3)] for _ in range(2)])  # [[0, 0, 0], [0, 0, 0]]
```

## Когда лучше обычный цикл

Comprehension нужен, чтобы **создать набор**. Бери обычный цикл, если:

- нужно что-то сделать, а не собрать: печатать, спрашивать;
- нужны `break` или несколько действий;
- строка не помещается на экран или её трудно прочитать вслух.

Короче — не значит лучше.

## Главное

- `[что for x in откуда if условие]`.
- `if` в конце отбирает, `if-else` в начале выбирает значение.
- `{k: v for ...}` — словарь, `{x for ...}` — множество.
- `any` и `all` проверяют весь набор.
- Сложное пиши обычным циклом.

## Ссылки

- [Учебник: list
  comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
