"""Замер времени сортировок и оценка порядка роста."""

import argparse
import csv
import math
import statistics
import time
from pathlib import Path

from .constants import CSV_PATH, MIN_REPEATS, SEED, SIZES
from .generators import (
    many_duplicates_list,
    nearly_sorted_list,
    random_list,
    reversed_list,
    sorted_list,
)
from .sort import heap_sort, selection_sort

GENERATORS = {
    "случайный": random_list,
    "отсортированный": sorted_list,
    "обратный": reversed_list,
    "почти отсортированный": nearly_sorted_list,
    "много дубликатов": many_duplicates_list,
}
SORTS = (selection_sort, heap_sort)
FIELDS = ["input_type", "size", "algorithm", "time_ms", "order"]


def measure(func, data, repeats=MIN_REPEATS):
    """Вернуть медианное время вызова func в секундах.

    Каждый запуск получает свою копию data, копирование не измеряется.

    Raises:
        ValueError: repeats меньше 5.
    """
    if repeats < MIN_REPEATS:
        raise ValueError("нужно не менее 5 повторов")
    times = []
    for _ in range(repeats):
        copy = data.copy()
        start = time.perf_counter()
        func(copy)
        times.append(time.perf_counter() - start)
    return statistics.median(times)


def estimate_order(small_size, small_time, big_size, big_time):
    """Оценить k в зависимости t ~ n^k по двум замерам."""
    return math.log(big_time / small_time) / math.log(big_size / small_size)


def run(sizes=SIZES, repeats=MIN_REPEATS, seed=SEED):
    """Замерить сортировки на всех типах и размерах входа.

    Поле order сравнивает замер с предыдущим размером и пусто для первого.
    """
    rows = []
    for name, generate in GENERATORS.items():
        previous = {}
        for size in sorted_sizes(sizes):
            data = generate(size, seed)
            for sort in SORTS:
                elapsed = measure(sort, data, repeats)
                order = ""
                if sort in previous:
                    order = f"{estimate_order(*previous[sort], size, elapsed):.2f}"
                previous[sort] = (size, elapsed)
                rows.append({
                    "input_type": name,
                    "size": size,
                    "algorithm": sort.__name__,
                    "time_ms": f"{elapsed * 1000:.3f}",
                    "order": order,
                })
    return rows


def sorted_sizes(sizes):
    """Вернуть различные размеры по возрастанию.

    Raises:
        ValueError: есть размер меньше 2.
    """
    if any(size < 2 for size in sizes):
        raise ValueError("размер должен быть не меньше 2")
    return heap_sort(list(set(sizes)))


def save_csv(rows, path):
    """Сохранить результаты в CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main():
    """Запустить замеры, вывести и сохранить результаты."""
    parser = argparse.ArgumentParser(
        prog="package", description="Benchmark сортировок")
    parser.add_argument("--sizes", type=int, nargs="+", default=list(SIZES))
    parser.add_argument("--repeats", type=int, default=MIN_REPEATS)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--output", type=Path, default=CSV_PATH)
    args = parser.parse_args()

    rows = run(args.sizes, args.repeats, args.seed)
    save_csv(rows, args.output)
    for row in rows:
        print(*row.values(), sep=" | ")
