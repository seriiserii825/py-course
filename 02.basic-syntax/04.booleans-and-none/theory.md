# bool, None, сравнения и логика

## Коротко

`bool` — тип с двумя значениями: `True` и `False`. Пишутся с **большой** буквы.
Обычно они получаются из сравнений:

```python
age = 20
print(age > 18)   # True
print(age == 30)  # False
```

## Сравнения

| Оператор   | Значение                 |
| ---------- | ------------------------ |
| `==`       | равно                    |
| `!=`       | не равно                 |
| `<`, `>`   | меньше, больше           |
| `<=`, `>=` | не больше, не меньше     |

Не путай: `=` присваивает, `==` сравнивает.

Значения разных типов обычно не равны, но целое и дробное сравниваются по
величине:

```python
print(5 == "5")  # False
print(5 == 5.0)  # True
```

Оператора `===` в Python нет: `==` и так не преобразует строку в число.

Сравнения можно объединять в цепочку, как в математике:

```python
age = 20
print(18 <= age < 65)  # True
```

Строки сравниваются по алфавиту, но большие буквы идут раньше маленьких:

```python
print("apple" < "banana")  # True
print("Zebra" < "apple")   # True
```

## Логика: and, or, not

В JavaScript это `&&`, `||` и `!`, в Python — слова:

- `and` — истина, если верно **и то, и другое**;
- `or` — истина, если верно **хотя бы одно**;
- `not` — наоборот.

```python
age = 20
has_ticket = False
print(age >= 18 and has_ticket)  # False
print(age >= 18 or has_ticket)   # True
print(not has_ticket)            # True
```

Порядок: сначала `not`, потом `and`, потом `or`. Если условие сложное, ставь
скобки: так понятнее.

### Частая ошибка

```python
color = "blue"
print(color == "red" or "green")  # green
```

Python читает это как `(color == "red") or "green"`. Нужно сравнить оба раза:

```python
color = "blue"
print(color == "red" or color == "green")  # False
```

## Истинные и ложные значения

Любое значение можно проверить как `True` или `False`. **Ложные**:

- `False` и `None`;
- ноль: `0`, `0.0`;
- всё пустое: `""`, `[]`, `{}`.

Остальное — истинное:

```python
print(bool(0))    # False
print(bool(""))   # False
print(bool([]))   # False
print(bool("0"))  # True
print(bool(-1))   # True
```

После JavaScript обрати внимание: пустой список `[]` в Python **ложный**.

### and и or возвращают значение

`or` возвращает первое истинное значение, а если его нет — последнее. Так задают
значение по умолчанию:

```python
name = ""
print(name or "Гость")  # Гость
```

Осторожно: `0` и `""` тоже ложные, и значение по умолчанию заменит и их.

Если результат уже ясен, вторую часть Python не вычисляет. Поэтому здесь нет
ошибки деления на ноль:

```python
count = 0
print(count != 0 and 10 / count > 1)  # False
```

## None

`None` означает «значения нет». Это аналог `null`, а отдельного `undefined` в
Python нет:

```python
phone = None
print(phone)  # None
```

`None` — это не `0` и не пустая строка:

```python
print(None == 0)   # False
print(None == "")  # False
```

Проверяют его через `is`:

```python
phone = None
print(phone is None)      # True
print(phone is not None)  # False
```

Функции, которые ничего не возвращают, дают `None`. Например, `print`:

```python
result = print("hi")  # hi
print(result)         # None
```

## Чем `is` отличается от `==`

- `==` — **значения** равны?
- `is` — это **один и тот же объект**?

```python
a = [1, 2]
b = [1, 2]
print(a == b)  # True
print(a is b)  # False
```

Как две одинаковые книги: содержание то же, но книг две. На практике `is` нужен
почти только для `None`, всё остальное сравнивай через `==`.

## Главное

- `True`, `False`, `None` — с большой буквы.
- `=` присваивает, `==` сравнивает, `is` используют с `None`.
- `and`, `or`, `not` вместо `&&`, `||`, `!`.
- Ноль, `None` и всё пустое — ложные значения.

## Ссылки

- [Проверка на
  истинность](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)
- [Сравнения](https://docs.python.org/3/library/stdtypes.html#comparisons)
