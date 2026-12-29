# Циклы: for, while, range, break, continue

## Коротко

Цикл повторяет код. `for` перебирает готовый набор значений, `while` работает,
пока условие истинно:

```python
for letter in "abc":
    print(letter)
```

```text
a
b
c
```

Чаще нужен `for`. `while` берут, когда число повторов заранее неизвестно.

## for

`for` по очереди кладёт каждое значение в переменную и выполняет блок. Имя
переменной выбираешь ты:

```python
for city in ["Кишинёв", "Бельцы"]:
    print(f"Город: {city}")
```

```text
Город: Кишинёв
Город: Бельцы
```

Это аналог `for...of` в JavaScript. Цикла `for (let i = 0; ...)` в Python нет.

## range: числа по порядку

`range` выдаёт числа. **Конец не входит**, как в срезах:

```python
for i in range(3):
    print(i)
```

```text
0
1
2
```

| Запись            | Числа           |
| ----------------- | --------------- |
| `range(5)`        | 0, 1, 2, 3, 4   |
| `range(2, 5)`     | 2, 3, 4         |
| `range(0, 10, 3)` | 0, 3, 6, 9      |
| `range(3, 0, -1)` | 3, 2, 1         |

Третье число — шаг. Чтобы сразу увидеть числа, преобразуй `range` в список:

```python
print(list(range(2, 5)))  # [2, 3, 4]
```

Если само число не нужно, переменную называют `_`:

```python
for _ in range(2):
    print("Ура!")
```

```text
Ура!
Ура!
```

## Накопление результата

Частый приём: создать переменную **до** цикла и менять её внутри:

```python
total = 0
for number in range(1, 5):
    total += number
print(total)  # 10
```

Если написать `total = 0` внутри цикла, сумма будет обнуляться на каждом шаге.

`print` здесь стоит без отступа, поэтому выполняется один раз, после цикла.

Так же считают подходящие значения:

```python
count = 0
for letter in "banana":
    if letter == "a":
        count += 1
print(count)  # 3
```

## Номер и значение: enumerate

`enumerate` даёт сразу номер и значение:

```python
for number, city in enumerate(["Кишинёв", "Бельцы"], start=1):
    print(f"{number}. {city}")
```

```text
1. Кишинёв
2. Бельцы
```

Без `start` счёт идёт с нуля.

## Два набора сразу: zip

`zip` идёт по двум наборам одновременно и останавливается на самом коротком:

```python
names = ["Ann", "Bob"]
ages = [30, 25]
for name, age in zip(names, ages):
    print(f"{name}: {age}")
```

```text
Ann: 30
Bob: 25
```

## while

`while` проверяет условие перед каждым повтором:

```python
count = 3
while count > 0:
    print(count)
    count -= 1
print("Пуск!")
```

```text
3
2
1
Пуск!
```

Если забыть `count -= 1`, условие никогда не станет ложным и цикл будет
**бесконечным**. Останови программу через `Ctrl+C`.

## break: выйти из цикла

`break` сразу прекращает цикл:

```python
for number in range(1, 100):
    if number * number > 50:
        print(number)
        break
```

```text
8
```

Вместе с `while True` он помогает спрашивать, пока ответ не подойдёт:

```python
while True:
    answer = input("Введи да или нет: ")
    if answer == "да" or answer == "нет":
        break
    print("Не понял")
print("Спасибо")
```

`while True` — намеренно бесконечный цикл, выход из него только через `break`.

## continue: пропустить шаг

`continue` пропускает остаток блока и переходит к следующему значению:

```python
for number in range(1, 6):
    if number % 2 == 0:
        continue
    print(number)
```

```text
1
3
5
```

## else у цикла

Блок `else` после цикла выполняется, если `break` **не сработал**. Это удобно
при поиске:

```python
number = 7
for divider in range(2, number):
    if number % divider == 0:
        print("Составное")
        break
else:
    print("Простое")
```

```text
Простое
```

`else` стоит на одном уровне с `for`, а не с `if`.

## Вложенные циклы

Внутренний цикл проходит полностью на каждом шаге внешнего:

```python
for row in range(1, 4):
    for column in range(1, 4):
        print(row * column, end=" ")
    print()
```

```text
1 2 3
2 4 6
3 6 9
```

`end=" "` оставляет числа на одной строке, пустой `print()` переводит строку.

`break` выходит только из **своего**, внутреннего цикла.

## Случайные числа

Для игр пригодится модуль `random`:

```python
import random

number = random.randint(1, 10)
print(1 <= number <= 10)  # True
```

`randint(1, 10)` даёт случайное целое от 1 до 10, здесь **оба** конца входят.

## Главное

- `for` — перебрать набор, `while` — повторять, пока верно условие.
- В `range(a, b)` конец не входит.
- Переменную для суммы создают до цикла.
- `break` выходит из цикла, `continue` пропускает шаг.
- Нужен номер — `enumerate`, два набора — `zip`.

## Ссылки

- [Учебник: for и
  range](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
