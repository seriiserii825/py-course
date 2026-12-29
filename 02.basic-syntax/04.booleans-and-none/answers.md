# Ответы: bool, None, сравнения и логика

Номера совпадают с заданиями в [practice.md](practice.md).

## 1. Предскажи результат

```python
print(5 == 5.0)          # True
print(5 == "5")          # False
print("a" != "A")        # True
print(1 < 5 < 3)         # False
print(not True or True)  # True
print(bool("False"))     # True
print(bool(""))          # False
```

`"False"` — непустая строка, поэтому она истинная.

## 2. Доступ

```python
age = 20
has_ticket = True
is_banned = False
print(age >= 18 and has_ticket and not is_banned)  # True
```

Писать `has_ticket == True` не нужно: переменная уже `bool`.

## 3. Диапазон

```python
temperature = 22
print(18 <= temperature <= 25)  # True
```

## 4. Значение по умолчанию

```python
city = ""
print(city or "Не указан")  # Не указан
```

## 5. Исправь ошибку

Python сравнивает `size` только с `"small"`, а `"medium"` проверяет отдельно.
Непустая строка истинная, поэтому `or` вернул её.

```python
size = "large"
print(size == "small" or size == "medium")  # False
```

## 6. Чётное и положительное

```python
number = 14
print(number % 2 == 0 and number > 0)  # True
```

## 7. None

```python
email = None
print(email is not None)  # False
```

`print(print("a"))` выведет `a`, потом `None`. Внутренний `print` печатает `a` и
ничего не возвращает, то есть даёт `None`. Его и печатает внешний.

## Проверь себя

- `=` присваивает значение, `==` сравнивает.
- `==` сравнивает значения, `is` проверяет, что это один и тот же объект.
- `False`, `None`, ноль и всё пустое: `""`, `[]`, `{}`.
- `None` — значения нет. `0` — число, `""` — строка, просто пустая.
