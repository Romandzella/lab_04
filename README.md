# Алгоритмический мини-пакет

Пакет `algolab` вычисляет числа Фибоначчи двумя способами, содержит пузырьковую сортировку, сортировку слиянием, стек и генераторы наборов данных. Через benchmark можно сравнить скорость обеих сортировок на массивах разных типов и размеров

## Установка

Нужен Python 3.12 или новее и `uv`

```bash
uv sync
```

## Использование

```python
from algolab import (
    Stack,
    bubble_sort,
    fibonacci_iterative,
    fibonacci_recursive,
    merge_sort,
)
from algolab.datasets import generate_dataset

print(fibonacci_iterative(10), fibonacci_recursive(10))
items = generate_dataset(10, "random", seed=42)
print(bubble_sort(items))
print(merge_sort(items))

stack = Stack[int]()
stack.push(10)
stack.push(20)
print(stack.peek())
print(stack.pop(), len(stack), bool(stack))
```

Числа Фибоначчи начинаются с 0 и 1, каждое следующее число равно сумме двух предыдущих. Аргумент `n` — неотрицательный целый номер числа, отсчёт с нуля. Стек работает по принципу LIFO, то есть последний добавленный элемент извлекается первым

Обе сортировки возвращают новый список и сравнивают элементы через `<`. Можно сортировать числа, строки или другие сравнимые объекты. Параметр `key` позволяет задать ключ для сравнения

Виды наборов для `generate_dataset(size, kind, seed=42)`

- `random` — случайные целые числа от `-size` до `size`
- `sorted` — числа от 0 до `size - 1` по возрастанию
- `reverse` — те же числа по убыванию
- `nearly_sorted` — отсортированный список с небольшим количеством перестановок
- `duplicates` — случайные числа от -2 до 2 с большим количеством повторов

Случайные наборы используют свой объект `Random(seed)`. При одинаковом seed получится одинаковый список, а при разных seed случайные наборы обычно отличаются. Отсортированный и обратный наборы всегда одинаковы для данного размера

### Benchmark

```bash
uv run python -m algolab benchmark --sizes 100 1000 10000 --repeats 5 --seed 42
uv run python -m algolab benchmark --output benchmark.csv
```

- `--sizes` — размеры массивов, по умолчанию 100, 1000 и 10000
- `--repeats` — число повторов, минимум 5
- `--seed` — seed генератора, по умолчанию 42
- `--output` — путь для CSV-отчёта, без него CSV выводится в stdout

Для каждого размера и типа набора создаётся один исходный список. Перед каждым запуском делается его копия. Затем измеряется только вызов сортировки через `perf_counter`. В отчёт записывается медиана всех повторов в секундах

## Ошибки и коды выхода

- Фибоначчи с неправильным типом аргумента вызывает `TypeError`, с отрицательным номером — `ValueError`
- Длина рекурсии Python ограничена. Рекурсивный Фибоначчи также быстро замедляется из-за повторных вычислений, поэтому для больших n удобнее итеративная версия
- Сортировки при попытке сравнивать несовместимые типы вызывают `TypeError`. Требуется, чтобы элементы (или их ключи) были сравнимы
- `pop` и `peek` пустого стека вызывают `EmptyStackError` (наследуется от `IndexError`)
- Неверный размер или вид набора вызывает `ValueError`
- У quickselect неверный индекс вызывает `IndexError`, индекс другого типа — `TypeError`
- CLI выводит сообщение об ошибке в stderr, возвращает 2 при ошибке аргументов или записи и 0 при успешном запуске

## Как устроен проект

```text
src/algolab/
    __init__.py
    __main__.py
    cli.py
    recurrence.py
    sorting.py
    structures.py
    datasets.py
    benchmark.py
    external.py
tests/
    test_recurrence.py
    test_sorting.py
    test_structures.py
    test_datasets.py
    test_benchmark.py
    test_challenges.py
```

`recurrence.py`, `sorting.py` и `structures.py` содержат сами алгоритмы. Пузырёк сравнивает соседние элементы и меняет их местами, если они стоят в неправильном порядке. За проход самое большое число в необработанной части перемещается в конец. Слияние делит список пополам, сортирует половины и соединяет их за один проход

`datasets.py` создаёт входные наборы, а `benchmark.py` выполняет замеры и формирует CSV. CLI лишь разбирает аргументы и выводит готовый отчёт

## Анализ сложности

| Алгоритм | Время | Дополнительная память |
| --- | --- | --- |
| Фибоначчи итеративно | O(n) | O(1) |
| Фибоначчи рекурсивно | O(2ⁿ), верхняя оценка | O(n) для стека вызовов |
| Пузырьковая | O(n) лучший, O(n²) средний и худший | O(n) с учётом копии и ключей |
| Слияние | O(n log n) во всех случаях | O(n) для списков и O(log n) для рекурсии |
| Стек push/pop | Амортизированное O(1) | O(n) для хранения всех элементов |
| Стек peek, len, bool | O(1) | O(1) |
| Генераторы | O(n) | O(n) для списка |
| Quickselect | O(n) в среднем, O(n²) в худшем случае | O(n) |
| Radix | O(d(n + 10)), где d — число разрядов | O(n + 10) |

Итеративный Фибоначчи за n шагов заменяет пару предыдущих чисел новой парой. Рекурсивный повторно вычисляет одни и те же значения, у каждого вызова до двух дочерних вызовов. Глубина стека не превышает O(n). Сложность указана по числу арифметических операций и хранимых чисел

В сортировке слиянием на каждом уровне рекурсии все части суммарно обрабатывают n элементов. Уровней примерно log₂ n, поэтому время O(n log n). Пузырьковой сортировке в худшем случае нужно (n − 1) + (n − 2) + ... + 1 сравнений, то есть O(n²). Если за первый проход не случилось ни одного обмена, список уже отсортирован и цикл завершится за O(n)

Сами обмены в пузырьке требуют O(1) дополнительной памяти. В нашей функции создаётся новый список пар `(ключ, элемент)`, поэтому общая дополнительная память составляет O(n)

### Результаты замеров

Полный отчёт находится в `benchmark.csv`. Замеры сравнивают пять видов входа на трёх размерах, по пять повторов каждого варианта

Конкретное время зависит от процессора и нагрузки на систему. По мере роста размера выигрыш слияния на случайных и обратных наборах становится заметнее

## Дополнительные задания

- Параметр `key` поддерживается обеими основными сортировками, ключ каждого объекта вычисляется один раз
- Обе сортировки стабильны. Пузырёк обменивает соседей только при строгом неравенстве, при равенстве слияние выбирает элемент из левой части
- `quickselect(items, k)` ищет k-й элемент с нулевой индексацией, оставляя исходный список без изменений. Разбивает список на части меньше, равные и больше опорного элемента
- Benchmark автоматически создаёт CSV через `--output`
- `external_sort` из `algolab.external` сортирует текстовый файл с целыми числами, по одному числу в строке. Числа читаются блоками, каждый блок сортируется через merge sort, затем временные файлы сливаются попарно. Время работы O(n log n). При размере блока m для хранения чисел нужно O(m) памяти, плюс по одному пути на каждый временный файл — всего O(⌈n/m⌉) путей. На диске нужно O(n) места для чисел. Неверное число в файле или размер блока вызывает `ValueError`
- `radix_sort` распределяет целые числа по десяти корзинам от младшей цифры к старшей. Для отрицательных значений используется сдвиг на минимум списка. После каждого прохода список отсортирован по уже обработанным разрядам. Этот инвариант и совпадение итогового результата с эталоном проверяются через Hypothesis. Нецелые значения вызывают `TypeError`

```python
from algolab import bubble_sort, merge_sort, quickselect, radix_sort
from algolab.external import external_sort

items = [(2, "A"), (1, "B"), (2, "C")]
print(bubble_sort(items, key=lambda x: x[0]))
print(merge_sort(items, key=lambda x: x[0]))
print(quickselect([4, -1, 2, 4], 1))
print(radix_sort([5, -12, 0, 5, -3]))
# external_sort("input.txt", "sorted.txt", chunk_size=1000)
```

## Для защиты

### Установка и проверки

```bash
uv sync
uv run python -m pytest -v
uv run ruff check .
uv run python -m algolab --help
```

### Фибоначчи, сортировки и стек

```bash
uv run python - <<'PY'
from algolab import Stack, bubble_sort, fibonacci_iterative, fibonacci_recursive, merge_sort
from algolab.structures import EmptyStackError

print(fibonacci_iterative(10), fibonacci_recursive(10))
try:
    fibonacci_recursive(-1)
except ValueError as error:
    print(error)
for items in ([], [3], [1, 2, 3], [3, 2, 1], [4, -2, 1, 4]):
    before = items.copy()
    print(bubble_sort(items), merge_sort(items), items == before)
stack = Stack()
stack.push(10)
stack.push(20)
print(stack.peek(), len(stack), bool(stack))
print(stack.pop(), stack.pop(), len(stack), bool(stack))
try:
    stack.pop()
except EmptyStackError as error:
    print(error)
PY
```

Обе версии Фибоначчи дают 55, сортировки совпадают, исходные списки остаются прежними. Стек извлекает сначала 20, потом 10

### Наборы и benchmark

```bash
uv run python - <<'PY'
from algolab.datasets import DatasetKind, generate_dataset

for kind in DatasetKind:
    first = generate_dataset(10, kind, seed=42)
    print(kind, first, first == generate_dataset(10, kind, seed=42))
print(generate_dataset(10, seed=42) != generate_dataset(10, seed=43))
PY
uv run python -m algolab benchmark --sizes 100 1000 --repeats 5 --seed 42
uv run python -m algolab benchmark --output benchmark.csv
head benchmark.csv
uv run python -m algolab benchmark --repeats 4
echo $?
```

В `benchmark.csv` будет 30 строк результатов и заголовок. Команда с четырьмя повторами завершается с кодом 2. Проверку независимых входов и порядка замера можно показать отдельно

```bash
uv run python -m pytest tests/test_benchmark.py::test_benchmark_independent_inputs_and_timer -v
```

### Заметки по допам

- `key` — перед сортировкой каждому элементу ставится в пару его ключ. Сравниваются только ключи, в результате возвращаются сами элементы. Стабильность означает, что исходный порядок элементов с одинаковым ключом сохраняется
- Quickselect — в `[4, 1, 3, 2]` берём опорный элемент 3. Слева от него по значению остаются `[1, 2]`, поэтому второй по возрастанию элемент ищем только там. Ответ 2
- Внешняя сортировка — файл из четырёх чисел `[3, -1, 2, 0]` читаем блоками по два, записываем отсортированные `[-1, 3]` и `[0, 2]` в два файла. Слияние этих файлов по одному числу даёт `[-1, 0, 2, 3]`
- Radix — для `[21, 12, 0, 11]` сначала раскладываем числа по последней цифре и получаем `[0, 21, 11, 12]`. Затем раскладываем по цифре десятков, сохраняя порядок внутри корзин. Итог `[0, 11, 12, 21]`

```bash
uv run python -m pytest tests/test_sorting.py -v
uv run python -m pytest tests/test_challenges.py -v
uv run python - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
from algolab.external import external_sort

with TemporaryDirectory() as directory:
    source = Path(directory) / 'input.txt'
    output = Path(directory) / 'sorted.txt'
    source.write_text('3\n-1\n2\n3\n0\n', encoding='utf-8')
    before = source.read_bytes()
    external_sort(source, output, chunk_size=2)
    print(output.read_text(encoding='utf-8'))
    print(source.read_bytes() == before)
PY
```


1. В `sorting.py` открываем `_merge_sort` и `_merge`. Слияние каждого уровня обходится в O(n), деление пополам даёт O(log n) уровней. Вместе O(n log n) времени и O(n) дополнительной памяти для списков
2. В `tests/test_structures.py` добавляем тест, который кладёт в стек один элемент, вызываем `peek` несколько раз и после каждого проверяет, что `len(stack) == 1`. Это проверяет инвариант, что просмотр вершины не меняет размер
3. В `benchmark.py` показываем `data = original.copy()` перед `perf_counter()`. Если сортировка изменяет список на месте, то первый запуск отсортирует его, а следующие запуски получат уже отсортированные данные. Это исказит сравнение, особенно для пузырьковой сортировки. Копии делаются до начала замера
