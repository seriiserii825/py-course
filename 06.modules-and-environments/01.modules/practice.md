# Практика: модули, пакеты, import, `__name__`

Создай рабочую папку вне курса и выполняй задания в ней:

```bash
mkdir -p ~/Documents/python/py-practice/06/01
cd ~/Documents/python/py-practice/06/01
```

## 1. Свой модуль

- [ ] Создай `text_tools.py` с функциями `count_vowels(text)` и
  `is_palindrome(text)`.
- [ ] Используй их в `main.py` двумя способами: через `import` и через
  `from ... import`.

## 2. Проверка в модуле

- [ ] Добавь в `text_tools.py` обычный `print` с проверкой функции. Запусти
  `main.py`: что лишнее появилось?
- [ ] Исправь через `if __name__ == "__main__":`. Проверь оба файла.

## 3. Предскажи результат

- [ ] Что напечатает `python app.py`, а что — `python tool.py`?

```python
# tool.py
print("A", __name__)


def run():
    print("B")


if __name__ == "__main__":
    run()
```

```python
# app.py
import tool

print("C", __name__)
tool.run()
```

## 4. Пакет

- [ ] Собери такой пакет:

```text
main.py
bank/
├── __init__.py
├── accounts.py    create_account(owner), возвращает словарь
└── operations.py  deposit(account, amount), withdraw(account, amount)
```

- [ ] В `main.py` создай счёт `account`, пополни его и сними часть денег. В
  словаре счёта — ключи `owner` и `balance`.
- [ ] Сделай, чтобы работало `from bank import create_account`.

## 5. Запуск модуля пакета

- [ ] Подключи в `operations.py` функцию из `accounts.py` через
  `from .accounts import create_account` и добавь блок `__main__` с проверкой.
- [ ] Запусти файл как `python bank/operations.py`. Какая ошибка?
- [ ] Запусти правильно.

## 6. Где лежит модуль

- [ ] Выведи `sys.path` и `random.__file__`.
- [ ] Создай пустой `random.py` рядом с программой, которая вызывает
  `random.randint(1, 6)`. Что случилось? Удали файл.

## 7. Циклический импорт

- [ ] Создай `a.py` с `from b import y` и `x = 1`, а также `b.py` с
  `from a import x` и `y = 2`. Запусти `python -c "import a"` и прочитай ошибку.
  Как исправить?

## Проверь себя

Ответь вслух, не подглядывая в теорию:

- [ ] Чем модуль отличается от пакета?
- [ ] Что происходит с файлом при импорте?
- [ ] Зачем нужно `if __name__ == "__main__":`?
- [ ] Почему нельзя назвать файл `random.py`?

Если ответил на всё, отметь первый подпункт раздела 06 в `python.md`.
