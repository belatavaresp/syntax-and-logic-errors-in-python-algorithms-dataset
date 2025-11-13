"""
Queue Abstract Data Type (ADT)

Code error introduced by AI, changed indexError to IndexError in line 46 to fix the bug.
"""
from abc import ABCMeta, abstractmethod

class AbstractQueue(metaclass=ABCMeta):

    def __init__(self):
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    @abstractmethod
    def enqueue(self, value):
        pass

    @abstractmethod
    def dequeue(self):
        pass


class ArrayQueue(AbstractQueue):

    def __init__(self, capacity=10):
        super().__init__()
        self._array = [None] * capacity
        self._front = 0
        self._rear = 0

    def enqueue(self, value):
        if self._rear == len(self._array):
            self._expand()
        self._array[self._rear] = value
        self._rear += 1
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        value = self._array[self._front]
        self._array[self._front] = None
        self._front += 1
        self._size -= 1
        return value

    def _expand(self):
        self._array += [None] * len(self._array)
