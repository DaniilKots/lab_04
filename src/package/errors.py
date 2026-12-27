"""Исключения пакета."""


class EmptyQueueError(IndexError):
    """Операция над пустой очередью."""


class CycleError(ValueError):
    """Структура содержит ссылку на саму себя."""
