# quicksort code
from __future__ import annotations
import random
from typing import List

def quicksort(arr: List[int]) -> List[int]:
    copy = list(arr)
    _quicksort_in_place(copy, 0, len(copy) - 1)
    return copy

def _quicksort_in_place(a: List[int], low: int, high: int) -> None:
    if low < high:
        pivot_index = _partition(a, low, high)
        _quicksort_in_place(a, low, pivot_index - 1)
        _quicksort_in_place(a, pivot_index + 1, high)

def _partition(a: List[int], low: int, high: int) -> int:
    pivot = a[high]
    i = low - 1
    for j in range(low, high):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i+1], a[high] = a[high], a[i+1]
    return i+1

def randomized_quicksort(arr: List[int]) -> List[int]:
    copy = list(arr)
    _randomized_quicksort_in_place(copy, 0, len(copy) - 1)
    return copy

def _randomized_quicksort_in_place(a: List[int], low: int, high: int) -> None:
    if low < high:
        pivot_index = _randomized_partition(a, low, high)
        _randomized_quicksort_in_place(a, low, pivot_index - 1)
        _randomized_quicksort_in_place(a, pivot_index + 1, high)

def _randomized_partition(a: List[int], low: int, high: int) -> int:
    r = random.randint(low, high)
    a[r], a[high] = a[high], a[r]
    return _partition(a, low, high)
