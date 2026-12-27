# Лабораторная работа 4

Алгоритмический мини-пакет: обход вложенной структуры, selection sort, heap sort, priority queue, генераторы массивов и benchmark.

## Структура проекта

```text
lab_4/
├── src/
│   ├── benchmark.csv      
│   └── package/
│       ├── __init__.py
│       ├── __main__.py     # точка входа
│       ├── benchmark.py    # замер времени
│       ├── constants.py    # константы
│       ├── errors.py       # исключения
│       ├── generators.py   # генераторы массивов
│       ├── priority_queue.py  # класс PriorityQueue
│       ├── recur.py        # обход вложенной структуры
│       └── sort.py         # selection sort и heap sort
├── tests/
│   ├── test_benchmark.py
│   ├── test_generator.py
│   ├── test_priority_queue.py
│   ├── test_recur.py
│   └── test_sort.py
├── pyproject.toml
└── README.md
```

## Установка и запуск

```bash
cd lab_4
python3 -m venv .venv
source .venv/bin/activate
```

Запуск benchmark:

```bash
python -m package
```

Запуск тестов:

```bash
pytest
```

## Benchmark

Размеры 100, 1000 и 10000, 5 повторов, берётся медиана. Генерация и копирование массива в замер не входят, каждый запуск получает свою копию. Отчёт сохраняется в `src/benchmark.csv`.

Параметры запуска:

```bash
python -m package --sizes 100 500 --repeats 7 --seed 1 --output report.csv
```

Ожидание:

| Сортировка | Данные | Время | Память | При росте n в 10 раз | По замерам (1000 → 10000) |
|---|---|---|---|---|---|
| selection | любые | O(n²) | O(n) | ~×100 | ×90–120 |
| heap | любые из генераторов | O(n log n) | O(n) | ~×13 | ×10–24 |

Очередь: `push` и `pop` за O(log n), `peek` за O(1). Обход вложенной структуры: O(n) по времени и памяти.

## Функционал

| Функция | Что делает |
|---|---|
| `flatten_recursive(data)` | рекурсивно разворачивает вложенные списки и кортежи в плоский список |
| `flatten_iterative(data)` | то же самое без рекурсии |
| `selection_sort(data)` | сортировка выбором, возвращает новый список |
| `heap_sort(data)` | пирамидальная сортировка, возвращает новый список |
| `random_list(size, seed)` | случайный массив |
| `sorted_list(size, seed)` | отсортированный массив |
| `reversed_list(size, seed)` | обратный массив |
| `nearly_sorted_list(size, seed)` | почти отсортированный массив |
| `many_duplicates_list(size, seed)` | массив с большим количеством дубликатов |

Методы `PriorityQueue`:

| Метод | Что делает |
|---|---|
| `push(item, priority)` | добавляет элемент |
| `pop()` | извлекает следующий элемент |
| `peek()` | возвращает следующий элемент без извлечения |
| `len(queue)` | количество элементов |
| `bool(queue)` | `False`, если очередь пуста |

Чем меньше число, тем выше приоритет. При равном приоритете элементы выходят в порядке добавления.

Глубина рекурсии в Python ограничена (обычно 1000), поэтому для сильно вложенных структур нужна `flatten_iterative`.

## Ошибки

| Ситуация | Исключение |
|---|---|
| в сортировку передан не список | `TypeError` |
| элементы списка нельзя сравнить | `TypeError` |
| в обход передан не список и не кортеж | `TypeError` |
| структура содержит ссылку на саму себя | `CycleError` (наследник `ValueError`) |
| слишком глубокая вложенность в рекурсивном обходе | `RecursionError` |
| `pop` или `peek` на пустой очереди | `EmptyQueueError` (наследник `IndexError`) |
| приоритет не `int` и не `float` | `TypeError` |
| приоритет равен `NaN` | `ValueError` |
| размер набора отрицательный | `ValueError` |
| размер набора не целый | `TypeError` |
| меньше 5 повторов в benchmark | `ValueError` |
| размер меньше 2 в benchmark | `ValueError` |