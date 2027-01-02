# Экзамен: генератор HTML

Большая задача на весь урок. Решай её после `practice.md`, в файле
`prct/exam.py`.

**Понадобится:** `*args`, `**kwargs`, значения по умолчанию, параметры только по
имени, звёздочки при вызове.
**Из прошлых уроков:** функции с `return`, `join`, comprehensions, словари.

## Что получится

Маленькая библиотека, которая собирает страницу из вызовов функций. Похоже на
`React.createElement`:

```python
print(tag("a", "Course ", tag("b", "Python"), href="/python"))
```

```text
<a href="/python">Course <b>Python</b></a>
```

Все функции **возвращают** строку. Печатает только код внизу файла.

## Этап 1. Тег

- [ ] `tag(name, *children, **attrs)` собирает тег. Детей может быть сколько
      угодно, числа превращай в строки. Внутри: `content` — склеенные дети,
      `attributes` — склеенные атрибуты.

```python
print(tag("p"))                       # <p></p>
print(tag("p", "Hello", 5))           # <p>Hello5</p>
print(tag("div", id="main", lang="en"))
# <div id="main" lang="en"></div>
```

## Этап 2. Особые атрибуты

- [ ] `class` — слово Python, передать его по имени нельзя. Пусть работает
      `class_="big"`: подчёркивание в конце убирается.
- [ ] `True` выводит только имя, `False` и `None` убирают атрибут.
- [ ] Подчёркивание внутри становится дефисом: `data_id=7`.

```python
print(tag("button", "OK", class_="big", disabled=True, hidden=False))
# <button class="big" disabled>OK</button>
print(tag("p", data_id=7))
# <p data-id="7"></p>
```

## Этап 3. Готовые элементы

- [ ] `link(text, url, *, new_tab=False)` возвращает ссылку, а с `new_tab=True`
      добавляет `target="_blank"`. Вызов `link("a", "/", True)` должен давать
      `TypeError`.
- [ ] `make_list(*items, ordered=False, **attrs)` возвращает `<ul>` или `<ol>`.
      Остальные атрибуты уходят самому списку. Внутри: `list_tag` — `"ul"` или
      `"ol"`, `list_items` — готовые `<li>`.

```python
print(make_list("a", "b", ordered=True, class_="menu"))
# <ol class="menu"><li>a</li><li>b</li></ol>
```

Каждая из них вызывает `tag`, а не собирает строку заново.

## Этап 4. Таблица

- [ ] `make_table(rows, columns=None, **attrs)` строит таблицу из списка
      словарей. Без `columns` берутся ключи первого словаря. Если ключа нет,
      ячейка пустая. Для пустого `rows` без `columns` верни пустую таблицу.
      Внутри: `header` — строка заголовков, `body` — список остальных строк.

```python
users = [{"name": "Ann", "age": 30}, {"name": "Bob"}]
print(make_table(users))
```

Перенос строк добавлен для чтения, у тебя всё в одну строку:

```text
<table><tr><th>name</th><th>age</th></tr>
<tr><td>Ann</td><td>30</td></tr>
<tr><td>Bob</td><td></td></tr></table>
```

## Этап 5. Общие настройки

- [ ] `merge_attrs(*dicts, **extra)` объединяет сколько угодно словарей, правый
      побеждает. Исходные словари не меняются. Внутри: `merged` — новый словарь.
- [ ] Создай `BUTTON = {"class_": "btn", "type": "button"}` и сделай три кнопки
      через `tag("button", "OK", **merge_attrs(BUTTON, ...))`. Сохрани их в
      `save_button`, `cancel_button` и `delete_button`.

## Этап 6. Страница

- [ ] `page(title, *content, lang="en")` возвращает целую страницу, начиная с
      `<!DOCTYPE html>`.
- [ ] `html` — страница о себе: заголовок, список, таблица, ссылка. Выведи её,
      сохрани в файл и открой в браузере:

```bash
python exam.py > page.html
```

## Проверка

- [ ] Вызови `make_list("a")` и `make_table(users)` по два раза. Второй
      результат такой же, как первый?
- [ ] Нигде нет `[]` или `{}` в значениях по умолчанию.

## Со звёздочкой

- [ ] Замени в тексте `<` на `&lt;`, `>` на `&gt;`, `&` на `&amp;`. Сложность:
      вложенные теги трогать нельзя. Подумай, как отличить текст от тега.
