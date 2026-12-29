# Ответы: строки

Номера совпадают с заданиями в [practice.md](practice.md).

## 1. Срезы

```python
word = "programming"
print(word[0])     # p
print(word[-1])    # g
print(word[:4])    # prog
print(word[3:7])   # gram
print(word[-4:])   # ming
print(word[::-1])  # gnimmargorp
```

## 2. Приветствие

```python
name = "Ann"
birth_year = 1995
print(f"{name}, в 2026 году тебе исполняется {2026 - birth_year}")
```

## 3. Очистка

```python
email = "  Ann@Example.COM "
email = email.strip().lower()
print(email)  # ann@example.com
```

Методы можно вызывать цепочкой: `lower()` работает с результатом `strip()`.

## 4. Имя файла

```python
filename = "report.pdf"
print(filename.split(".")[0])     # report
print(filename.endswith(".pdf"))  # True
```

`split` вернул список `['report', 'pdf']`, `[0]` берёт из него первый элемент.

## 5. Скрытый номер

```python
card = "1234567812345678"
print("**** " * 3 + card[-4:])  # **** **** **** 5678
```

## 6. Чек

```python
item = "Кофе"
price = 45.5
count = 3
print(f"{item} x {count} = {price * count:.2f}")  # Кофе x 3 = 136.50
```

## 7. Исправь ошибки

Метод вернул новую строку, но результат не сохранён:

```python
word = "python"
word = word.upper()
print(word)  # PYTHON
```

Во втором случае строка складывается с числом. Проще всего f-строка:

```python
age = 30
print(f"Возраст: {age}")  # Возраст: 30
```

## 8. Палиндром

```python
word = "level"
print(word == word[::-1])  # True
```

## Проверь себя

- Конец среза не входит в результат: берутся символы 0 и 1.
- Её нельзя поменять на месте, можно только создать новую.
- `split` делит строку на список, `join` собирает строку из списка.
- `f"{number:.2f}"`.
