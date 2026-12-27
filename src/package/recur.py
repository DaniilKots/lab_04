"""Обход вложенной структуры из списков и кортежей."""

from .errors import CycleError


def flatten_recursive(data):
    """Рекурсивно собрать элементы вложенной структуры в плоский список.

    Raises:
        TypeError: data не список и не кортеж.
        CycleError: структура содержит ссылку на саму себя.
        RecursionError: вложенность превышает предел рекурсии Python.
    """
    _check_container(data)
    result = []
    _walk(data, result, set())
    return result


def flatten_iterative(data):
    """Собрать элементы вложенной структуры в плоский список без рекурсии.

    Raises:
        TypeError: data не список и не кортеж.
        CycleError: структура содержит ссылку на саму себя.
    """
    _check_container(data)
    result = []
    stack = [(data, iter(data))]
    active = {id(data)}
    while stack:
        container, items = stack[-1]
        for item in items:
            if isinstance(item, (list, tuple)):
                if id(item) in active:
                    raise CycleError("структура содержит цикл")
                active.add(id(item))
                stack.append((item, iter(item)))
                break
            result.append(item)
        else:
            stack.pop()
            active.remove(id(container))
    return result


def _check_container(data):
    if not isinstance(data, (list, tuple)):
        raise TypeError("ожидается список или кортеж")


def _walk(container, result, active):
    if id(container) in active:
        raise CycleError("структура содержит цикл")
    active.add(id(container))
    for item in container:
        if isinstance(item, (list, tuple)):
            _walk(item, result, active)
        else:
            result.append(item)
    active.remove(id(container))
