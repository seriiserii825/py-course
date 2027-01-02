# Практика: `*args`, `**kwargs`, значения по умолчанию

Создай рабочую папку вне курса и выполняй задания в ней:

```bash
mkdir -p ~/Documents/python/py-practice/05/02
cd ~/Documents/python/py-practice/05/02
```

## 1. Предскажи результат

- [x] Что напечатает код?

```python
def f(a, b=2, *args, **kwargs):
    print(a, b, args, kwargs)


f(1)
f(1, 5, 6, 7)
f(1, x=10)
f(*[1, 2, 3], **{"y": 4})
```

## 2. Приветствие

- [x] Напиши `greet(name, greeting="Hello", punctuation="!")`. Вызови её,
      изменив только `punctuation`.

## 3. Исправь ошибку

- [x] Почему вторая корзина не пустая? Исправь.

```python
def create_cart(owner, items=[]):
    items.append(f"gift for {owner}")
    return items


print(create_cart("Ann"))
print(create_cart("Bob"))
```

## 4. Среднее

- [x] `average(*numbers)` принимает сколько угодно чисел и возвращает среднее.
      Без аргументов возвращает `0`.
- [x] `scores` — список `[4, 8, 9]`. Вызови функцию с ним, не меняя её, и
      сохрани ответ в `result`.

## 5. Фильтр

- [ ] `find_users(users, **conditions)` возвращает пользователей, у которых
      совпали все условия. Внутри: `found` — список подходящих.

```python
users = [
    {"name": "Ann", "city": "Chisinau", "age": 30},
    {"name": "Bob", "city": "Balti", "age": 30},
]
print(find_users(users, city="Chisinau", age=30))
```

## 6. Только по имени

- [x] Напиши `round_price(price, *, digits=2, currency="MDL")`, которая
      возвращает строку вроде `10.50 MDL`. Проверь, что `round_price(10.5, 1)`
      даёт ошибку.

Подсказка: внутри f-строки число знаков можно подставить так:
`f"{price:.{digits}f}"`.

## Проверь себя

Ответь вслух, не подглядывая в теорию:

- [x] Почему нельзя писать `items=[]` в параметрах?
- [x] Какого типа `args` и `kwargs`?
- [x] Чем `*` в объявлении отличается от `*` при вызове?
- [x] Зачем в объявлении одиночная `*`?

Если ответил на всё, отметь второй подпункт раздела 05 в `python.md`.
