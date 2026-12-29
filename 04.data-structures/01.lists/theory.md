# Списки

## Коротко

Список (`list`) хранит много значений по порядку, и его можно менять:

```python
cities = ["Кишинёв", "Бельцы"]
cities.append("Орхей")
print(cities)       # ['Кишинёв', 'Бельцы', 'Орхей']
print(len(cities))  # 3
```

Это аналог массива в JavaScript. Пустой список — `[]`. Значения внутри могут
быть разных типов, но обычно хранят одинаковые.

## Номера и срезы

Всё как у строк (урок 02/03): счёт с нуля, `-1` — последний, конец среза не
входит:

```python
numbers = [10, 20, 30, 40]
print(numbers[0])    # 10
print(numbers[-1])   # 40
print(numbers[1:3])  # [20, 30]
print(numbers[::-1])  # [40, 30, 20, 10]
```

Если номера нет, будет `IndexError: list index out of range`.

В отличие от строки, элемент можно **заменить**:

```python
numbers = [10, 20, 30]
numbers[0] = 99
print(numbers)  # [99, 20, 30]
```

## Добавить

| Метод            | Что делает                           |
| ---------------- | ------------------------------------ |
| `append(x)`      | добавить один элемент в конец        |
| `insert(i, x)`   | вставить на место с номером `i`      |
| `extend(список)` | добавить все элементы другого списка |

```python
items = ["b"]
items.append("d")
items.insert(0, "a")
items.extend(["e", "f"])
print(items)  # ['a', 'b', 'd', 'e', 'f']
```

Не путай `append` и `extend`: `append` кладёт список целиком, как один элемент:

```python
items = [1]
items.append([2, 3])
print(items)  # [1, [2, 3]]
```

Сложение создаёт **новый** список: `[1] + [2]` даст `[1, 2]`.

## Удалить

| Запись         | Что делает                                       |
| -------------- | ------------------------------------------------ |
| `pop()`        | удалить последний и **вернуть** его              |
| `pop(i)`       | удалить элемент с номером `i` и вернуть его      |
| `remove(x)`    | удалить первое **значение** `x`                  |
| `del items[i]` | удалить по номеру, ничего не возвращая           |
| `clear()`      | удалить всё                                      |

```python
items = ["a", "b", "c", "d"]
last = items.pop()
print(last)   # d
items.remove("a")
print(items)  # ['b', 'c']
del items[0]
print(items)  # ['c']
```

Если значения нет, `remove` даст `ValueError`.

## Найти

```python
items = ["a", "b", "a"]
print("b" in items)      # True
print(items.count("a"))  # 2
print(items.index("b"))  # 1
```

`index` возвращает номер первого совпадения. Если значения нет, будет
`ValueError`, поэтому сначала проверяй через `in`.

## Сортировать

`sorted()` возвращает **новый** список, `.sort()` меняет сам список:

```python
numbers = [3, 1, 2]
print(sorted(numbers))  # [1, 2, 3]
print(numbers)          # [3, 1, 2]
numbers.sort()
print(numbers)          # [1, 2, 3]
```

По убыванию — с `reverse=True`:

```python
print(sorted([3, 1, 2], reverse=True))  # [3, 2, 1]
```

### Ловушка: методы, которые возвращают None

`sort`, `append`, `insert`, `extend`, `remove` меняют список и возвращают
`None`. Сохранять их результат нельзя:

```python
numbers = [3, 1, 2]
numbers = numbers.sort()
print(numbers)  # None
```

Список потерян. У строк наоборот: методы возвращают новую строку, и результат
нужно сохранять.

## Подсчёты

```python
prices = [10, 25, 5]
print(sum(prices))                # 40
print(min(prices), max(prices))   # 5 25
print(sum(prices) / len(prices))  # 13.333333333333334
```

У пустого списка `min` и `max` дадут `ValueError`, а деление на `len` —
`ZeroDivisionError`.

## Перебор

```python
names = ["Ann", "Bob"]
for name in names:
    print(name)
```

```text
Ann
Bob
```

Не удаляй элементы из списка, по которому идёт цикл: номера сдвигаются, и часть
элементов пропускается.

```python
numbers = [2, 4, 5]
for number in numbers:
    if number % 2 == 0:
        numbers.remove(number)
print(numbers)  # [4, 5]
```

Число 4 осталось. Правильно — собрать новый список:

```python
numbers = [2, 4, 5]
odd = []
for number in numbers:
    if number % 2 != 0:
        odd.append(number)
print(odd)  # [5]
```

## Список списков

Так хранят таблицу. Первый номер — строка, второй — столбец:

```python
table = [
    [1, 2, 3],
    [4, 5, 6],
]
print(table[1])     # [4, 5, 6]
print(table[1][0])  # 4
for row in table:
    print(sum(row))
```

```text
[4, 5, 6]
4
6
15
```

## Главное

- Список упорядочен, его можно менять.
- `append` — один элемент, `extend` — все из другого списка.
- `pop` удаляет по номеру, `remove` — по значению.
- `sorted()` возвращает новый список, `.sort()` меняет старый и даёт `None`.
- Не удаляй элементы во время перебора.

## Ссылки

- [Учебник:
  списки](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
