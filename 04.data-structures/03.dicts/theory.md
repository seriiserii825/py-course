# Словари

## Коротко

Словарь (`dict`) хранит пары «ключ — значение». Значение достают по ключу, а не
по номеру:

```python
user = {"name": "Ann", "age": 30}
print(user["name"])  # Ann
user["age"] = 31
print(user)          # {'name': 'Ann', 'age': 31}
```

Похоже на объект в JavaScript, но ключи-строки пишут **в кавычках**, а
обращаются только через `[]`: `user.name` не сработает.

## Добавить, изменить, удалить

Запись одна и та же: если ключа нет, он появится, если есть — значение
заменится:

```python
user = {"name": "Ann"}
user["city"] = "Кишинёв"
user["name"] = "Kate"
print(user)  # {'name': 'Kate', 'city': 'Кишинёв'}

del user["city"]
print(user)  # {'name': 'Kate'}
```

`pop` удаляет ключ и возвращает значение:

```python
user = {"name": "Ann", "age": 30}
age = user.pop("age")
print(age, user)  # 30 {'name': 'Ann'}
```

Пустой словарь — `{}`. Число пар — `len(user)`.

## Если ключа нет

```python
user = {"name": "Ann"}
print(user["phone"])
```

```text
KeyError: 'phone'
```

`get` вместо ошибки вернёт `None` или твоё значение по умолчанию:

```python
user = {"name": "Ann"}
print(user.get("phone"))         # None
print(user.get("phone", "нет"))  # нет
```

`in` проверяет **ключи**, а не значения:

```python
user = {"name": "Ann"}
print("name" in user)  # True
print("Ann" in user)   # False
```

Когда что брать:

- ключ обязан быть — `user["name"]`, ошибка сразу покажет проблему;
- ключа может не быть — `get`.

## Перебор

```python
prices = {"хлеб": 12, "молоко": 25}
for name, price in prices.items():
    print(f"{name}: {price}")
```

```text
хлеб: 12
молоко: 25
```

| Запись     | Что перебирает        |
| ---------- | --------------------- |
| `d`        | ключи                 |
| `d.keys()` | ключи                 |
| `d.values()` | значения            |
| `d.items()` | кортежи (ключ, значение) |

```python
prices = {"хлеб": 12, "молоко": 25}
print(sum(prices.values()))  # 37
print(list(prices))          # ['хлеб', 'молоко']
```

Порядок пар — порядок добавления.

Добавлять и удалять ключи во время перебора нельзя, будет `RuntimeError`.

## Подсчёт

Самый частый приём со словарём:

```python
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)  # {'b': 1, 'a': 3, 'n': 2}
```

Если буквы ещё нет, `get` вернёт `0`, и счёт начнётся с единицы.

## Группировка

Когда по одному ключу нужно собрать несколько значений, значением делают список:

```python
words = ["кот", "арбуз", "кит", "апельсин"]
groups = {}
for word in words:
    first = word[0]
    if first not in groups:
        groups[first] = []
    groups[first].append(word)
print(groups)  # {'к': ['кот', 'кит'], 'а': ['арбуз', 'апельсин']}
```

`setdefault` делает проверку сам: вернёт значение, а если ключа нет, сначала
создаст его:

```python
groups = {}
for word in ["кот", "арбуз", "кит"]:
    groups.setdefault(word[0], []).append(word)
print(groups)  # {'к': ['кот', 'кит'], 'а': ['арбуз']}
```

## Объединить два словаря

```python
default = {"theme": "light", "lang": "ru"}
custom = {"theme": "dark"}
print(default | custom)  # {'theme': 'dark', 'lang': 'ru'}
```

При совпадении ключей побеждает правый. `default | custom` создаёт новый
словарь, а `default.update(custom)` меняет старый.

## Какими могут быть ключи

Ключ должен быть **неизменяемым**: строка, число, кортеж. Список не подойдёт:

```python
places = {(0, 0): "старт"}
print(places[(0, 0)])  # старт
bad = {[0, 0]: "старт"}
```

```text
старт
TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
```

Ключи не повторяются. Значения могут быть любыми.

## Вложенные словари

Так выглядят данные из интернета:

```python
user = {
    "name": "Ann",
    "address": {"city": "Кишинёв"},
    "phones": ["111", "222"],
}
print(user["address"]["city"])  # Кишинёв
print(user["phones"][0])        # 111
```

Часто встречается список словарей:

```python
users = [
    {"name": "Ann", "age": 30},
    {"name": "Bob", "age": 17},
]
for user in users:
    if user["age"] >= 18:
        print(user["name"])
```

```text
Ann
```

## Главное

- `d[key]` даёт `KeyError`, если ключа нет, `d.get(key)` — `None`.
- `in` проверяет ключи.
- Перебор пар — `for key, value in d.items()`.
- Подсчёт — `d[key] = d.get(key, 0) + 1`.
- Ключ должен быть неизменяемым.

## Ссылки

- [Учебник:
  словари](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [Методы
  словаря](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)
