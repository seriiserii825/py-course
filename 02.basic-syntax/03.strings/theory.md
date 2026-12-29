# Строки, срезы, f-строки

## Коротко

Строка (`str`) — это текст в кавычках. Одинарные и двойные кавычки равнозначны:

```python
first = "hello"
second = 'hello'
print(first == second)  # True
```

`ruff` по умолчанию ставит двойные. Одинарные удобны, когда внутри есть двойные:

```python
print('Он сказал "привет"')  # Он сказал "привет"
```

Текст на несколько строк пишут в тройных кавычках:

```python
text = """Первая строка
Вторая строка"""
print(text)
```

## Специальные символы

| Запись | Значение        |
| ------ | --------------- |
| `\n`   | новая строка    |
| `\t`   | табуляция       |
| `\\`   | обратная черта  |
| `\"`   | кавычка         |

Если `\` нужен как обычный символ, поставь перед строкой `r`:

```python
print(r"C:\new\table")  # C:\new\table
```

## Сложение, повтор, длина

```python
print("Py" + "thon")   # Python
print("-" * 10)        # ----------
print(len("Python"))   # 6
```

Складывать можно только строку со строкой. С числом будет ошибка:

```python
print("Цена: " + 5)
```

```text
TypeError: can only concatenate str (not "int") to str
```

Число превращает в строку функция `str()`, но удобнее f-строка, о ней ниже:

```python
print("Цена: " + str(5))  # Цена: 5
```

## Символ по номеру

Символы нумеруются **с нуля**. Отрицательный номер считает с конца:

```text
  P   y   t   h   o   n
  0   1   2   3   4   5
 -6  -5  -4  -3  -2  -1
```

```python
word = "Python"
print(word[0])   # P
print(word[-1])  # n
```

Если номера нет, будет `IndexError: string index out of range`.

## Срезы

Срез берёт часть строки: `строка[начало:конец]`. **Конец не входит** в
результат:

```python
word = "Python"
print(word[0:2])  # Py
print(word[2:5])  # tho
```

Начало и конец можно пропустить:

```python
word = "Python"
print(word[:2])   # Py
print(word[2:])   # thon
print(word[-3:])  # hon
```

Третье число — шаг. С шагом `-1` строка переворачивается:

```python
word = "Python"
print(word[::2])   # Pto
print(word[::-1])  # nohtyP
```

В отличие от номера, срез за границами строки ошибки не даёт:

```python
print("Python"[:100])  # Python
```

## Строку нельзя изменить

```python
word = "Python"
word[0] = "J"
```

```text
TypeError: 'str' object does not support item assignment
```

Вместо этого создают новую строку:

```python
word = "Python"
word = "J" + word[1:]
print(word)  # Jython
```

## Методы

**Метод** — это функция, которая принадлежит значению и вызывается через точку:

```python
text = "  Hello, World  "
print(text.strip())                  # Hello, World
print("Hello".upper())               # HELLO
print("Hello".lower())               # hello
print("a-b-c".replace("-", "+"))     # a+b+c
print("banana".count("a"))           # 3
print("banana".find("n"))            # 2
print("photo.jpg".endswith(".jpg"))  # True
print("123".isdigit())               # True
```

`find` возвращает номер первого совпадения или `-1`, если его нет.

Методы **не меняют** строку, а возвращают новую. Результат нужно сохранить:

```python
name = "ann"
name.upper()
print(name)  # ann
name = name.upper()
print(name)  # ANN
```

Методы можно вызывать цепочкой, слева направо. Каждый следующий работает с
результатом предыдущего:

```python
print("  Hello ".strip().upper())  # HELLO
```

### Разделить и соединить

`split` делит строку и возвращает **список**, `join` собирает строку из списка:

```python
print("a,b,c".split(","))        # ['a', 'b', 'c']
print("-".join(["a", "b", "c"]))  # a-b-c
```

`split()` без аргумента делит по пробелам.

Элемент списка берут по номеру, как символ строки:

```python
parts = "2026-12-28".split("-")
print(parts[0])   # 2026
print(parts[-1])  # 28
```

Подробно списки разберём в разделе 04.

### Проверка на вхождение

```python
print("Py" in "Python")    # True
print("java" in "Python")  # False
```

## f-строки

Это главный способ подставить значения в текст. Перед кавычкой ставят `f`, а
значения пишут в `{}`:

```python
name = "Ann"
age = 30
print(f"{name}, {age} лет")         # Ann, 30 лет
print(f"Через год: {age + 1} год")  # Через год: 31 год
```

Аналог в JavaScript — `` `${name}` ``, но здесь без `$`.

После двоеточия задают формат:

```python
price = 1234567.891
print(f"{price:.2f}")   # 1234567.89
print(f"{price:,.2f}")  # 1,234,567.89
print(f"{0.25:.0%}")    # 25%
print(f"{7:03}")        # 007
```

Для отладки удобен знак `=`:

```python
count = 5
print(f"{count=}")  # count=5
```

## Главное

- Номера символов начинаются с нуля, `-1` — последний.
- В срезе конец не входит в результат.
- Строка неизменяема, методы возвращают новую.
- Для подстановки значений — f-строки.

## Ссылки

- [Методы строк](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Формат в f-строках](https://docs.python.org/3/library/string.html#formatspec)
