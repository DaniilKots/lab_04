"""Алгоритмический мини-пакет."""

from .errors import CycleError, EmptyQueueError
from .generators import (
    many_duplicates_list,
    nearly_sorted_list,
    random_list,
    reversed_list,
    sorted_list,
)
from .priority_queue import PriorityQueue
from .recur import flatten_iterative, flatten_recursive
from .sort import heap_sort, selection_sort

__all__ = [
    "CycleError",
    "EmptyQueueError",
    "PriorityQueue",
    "flatten_iterative",
    "flatten_recursive",
    "heap_sort",
    "many_duplicates_list",
    "nearly_sorted_list",
    "random_list",
    "reversed_list",
    "selection_sort",
    "sorted_list",
]
