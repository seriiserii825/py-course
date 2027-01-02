# Практика: lambda, map, filter, sorted

Создай рабочую папку вне курса и выполняй задания в ней:

```bash
mkdir -p ~/Documents/python/py-practice/05/04
cd ~/Documents/python/py-practice/05/04
```

## 1. Предскажи результат

- [ ] Что напечатает код?

```python
print(sorted([3, -5, 1], key=abs))
print(list(map(len, ["a", "bbb"])))
print(list(filter(None, [0, 1, "", "x"])))
print((lambda a, b: a * b)(3, 4))
```

Подсказка: `filter(None, ...)` оставляет истинные значения.

## 2. Сортировка

- [ ] `by_price` — товары по цене, затем по названию.
- [ ] `by_count` — товары по убыванию количества, при равенстве — по возрастанию
  цены.
- [ ] `most_expensive` — самый дорогой товар. Найди его через `max`.

```python
products = [
    {"name": "cheese", "price": 90, "count": 3},
    {"name": "bread", "price": 12, "count": 10},
    {"name": "milk", "price": 25, "count": 3},
]
```

## 3. Частое слово

- [ ] `text` — любая строка на английском, `counts` — словарь «слово — сколько раз
  встретилось».
- [ ] `top_words` — три самых частых слова. Подсказка:
  `sorted(counts.items(), ...)`.

## 4. Перепиши

- [ ] Перепиши через comprehension:

```python
names = ["ann", "bob", "christina"]
result = list(map(str.upper, filter(lambda n: len(n) > 3, names)))
```

## 5. Числа из строки

- [ ] Спроси числа через пробел: `text`. Преобразуй их через `map` в список
  `numbers` и выведи сумму: `total`.

## 6. Калькулятор на словаре

- [ ] Перепиши `calculate(a, b, operation)` из урока 05/01 на словарь
  `operations` с функциями. Для незнакомой операции верни `None`.

## 7. Свой map

- [ ] Напиши `my_map(func, items)`, которая возвращает список, и
  `my_filter(func, items)`. Встроенные `map` и `filter` не используй.

## Проверь себя

Ответь вслух, не подглядывая в теорию:

- [ ] Чем `lambda` отличается от `def`?
- [ ] Что делает `key` в `sorted`?
- [ ] Почему после `map` пишут `list()`?
- [ ] Как отсортировать по двум признакам?

Если ответил на всё, отметь четвёртый подпункт раздела 05 в `python.md`.
