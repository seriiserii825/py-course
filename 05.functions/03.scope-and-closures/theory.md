# Области видимости и замыкания

## Коротко

**Область видимости** — место, где имя доступно. Переменная, созданная в
функции, снаружи не видна:

```python
def f():
    secret = 5
    return secret


print(f())  # 5
print(secret)
```

```text
5
NameError: name 'secret' is not defined
```

## Где Python ищет имя

По порядку, от ближнего к дальнему:

1. **Local** — внутри текущей функции;
2. **Enclosing** — во внешней функции, если одна вложена в другую;
3. **Global** — на уровне файла;
4. **Built-in** — встроенные имена: `print`, `len`.

Первые буквы дают правило **LEGB**. Поэтому переменная `print = 5` закрывает
встроенную функцию: глобальное имя находится раньше.

```python
name = "global"


def show():
    name = "local"
    print(name)


show()
print(name)
```

```text
local
global
```

Внутри `show` создаётся **новая** переменная, глобальная не меняется.

## if и for область не создают

В отличие от `let` в JavaScript, переменная из `if` или цикла остаётся доступной
после него:

```python
for i in range(3):
    last = i * 10
print(i, last)  # 2 20
```

Область создают функции, классы и модули.

## Читать можно, присваивать нельзя

Глобальную переменную функция читает свободно:

```python
RATE = 20


def convert(amount):
    return amount * RATE


print(convert(5))  # 100
```

Но если в функции есть присваивание, имя считается **локальным во всей
функции**:

```python
count = 0


def increase():
    count += 1


increase()
```

```text
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

`count += 1` — это `count = count + 1`. Присваивание сделало `count` локальной,
а значения у неё ещё нет.

### global

`global` разрешает менять глобальную переменную:

```python
count = 0


def increase():
    global count
    count += 1


increase()
print(count)  # 1
```

Лучше так не делать: переменную может изменить любая функция, и ошибку трудно
найти. Передай значение и верни новое:

```python
def increase(count):
    return count + 1


count = 0
count = increase(count)
print(count)  # 1
```

Константы вроде `RATE` читать из функций нормально.

## Функция внутри функции

Функцию можно создать внутри другой и вернуть, как обычное значение:

```python
def make_multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)
print(double(10))  # 20
print(triple(10))  # 30
```

`make_multiplier` уже закончилась, но `multiply` помнит `factor`. Функция вместе
с запомненными переменными называется **замыканием** (closure). Работает так же,
как в JavaScript.

`return multiply` без скобок: возвращаем функцию, а не результат вызова.

### nonlocal

Чтобы **изменить** переменную внешней функции, нужен `nonlocal`:

```python
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


first = make_counter()
second = make_counter()
print(first())   # 1
print(first())   # 2
print(second())  # 1
```

У каждого счётчика своя переменная `count`.

### Ловушка: замыкания в цикле

Замыкание помнит **переменную**, а не её значение в тот момент:

```python
functions = []
for i in range(3):
    def show():
        return i

    functions.append(show)
print([f() for f in functions])  # [2, 2, 2]
```

К моменту вызова цикл закончился и `i` равна 2. Значение сохраняют через
параметр по умолчанию, ведь он вычисляется при объявлении:

```python
functions = []
for i in range(3):
    def show(value=i):
        return value

    functions.append(show)
print([f() for f in functions])  # [0, 1, 2]
```

## Зачем нужны замыкания

Чтобы настроить функцию один раз и потом вызывать, и чтобы хранить состояние без
глобальных переменных. На них построены **декораторы** (раздел 12).

## Главное

- Имя ищется по правилу LEGB: от ближнего к дальнему.
- `if` и `for` область видимости не создают.
- Присваивание в функции делает имя локальным.
- Вместо `global` передавай параметры и возвращай результат.
- Замыкание помнит переменные внешней функции, `nonlocal` позволяет их менять.

## Ссылки

- [Учебник: области
  видимости](https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces)
