# Ответы: ввод, вывод, преобразование типов

Номера совпадают с заданиями в [practice.md](practice.md).

## 1. Предскажи результат

```python
print(int("7") + 3)  # 10
print("7" * 3)       # 777
print(int(7.5))      # 7
print(float("7"))    # 7.0
print(bool("0"))     # True
print(str(5) + "5")  # 55
```

`int("7.5")` даст `ValueError`: строку с точкой `int()` не принимает. А
`int(7.5)` работает, потому что `7.5` — уже число.

## 2. Знакомство

```python
name = input("Имя: ")
birth_year = int(input("Год рождения: "))
print(f"{name}, в 2026 году тебе {2026 - birth_year}")
```

## 3. Прямоугольник

```python
width = float(input("Ширина: "))
height = float(input("Высота: "))
print(f"Площадь: {width * height:.2f}")
```

## 4. Дата

```python
day = input("День: ")
month = input("Месяц: ")
year = input("Год: ")
print(day, month, year, sep=".")
```

Числа здесь не нужны: мы ничего не считаем.

## 5. Исправь ошибку

`input()` вернул строки, и `+` их склеил. Нужно преобразовать:

```python
a = int(input("Первое число: "))
b = int(input("Второе число: "))
print(a + b)
```

## 6. Согласие

```python
answer = input("Согласен? (да/нет) ")
print(answer.strip().lower() == "да")
```

## 7. Итог раздела: разделить счёт

```python
amount = float(input("Сумма: "))
tip_percent = float(input("Чаевые, %: "))
people = int(input("Человек: "))

total = amount * (1 + tip_percent / 100)

print("-" * 30)
print(f"Итого: {total:,.2f}")
print(f"С каждого: {total / people:,.2f}")
```

## Проверь себя

- Всегда `str`.
- `TypeError` — неподходящий тип, `ValueError` — тип подходит, но значение
  нельзя использовать.
- Строка непустая, а любая непустая строка истинная.
- `sep` — разделитель между значениями, `end` — то, что ставится в конце.
