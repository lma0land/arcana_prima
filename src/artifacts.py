"""
Модуль артефактов Кодекса Нитей.
Демонстрирует принцип абстракции через ABC и typing.Protocol.
"""
from abc import ABC, abstractmethod
from typing import List
from src.threads import Thread


class Artifact(ABC):
    """
    Абстрактный базовый класс артефакта.
    Абстракция: пользователь знает только activate() и durability,
    не зная деталей реализации внутри.
    """

    def __init__(self, name: str, durability: float = 100.0):
        self._name = name
        self.__durability = durability

    @property
    def name(self) -> str:
        return self._name

    @property
    def durability(self) -> float:
        return self.__durability

    def _reduce_durability(self, amount: float):
        self.__durability = max(0.0, self.__durability - amount)

    @abstractmethod
    def activate(self, thread: Thread) -> float:
        """Активировать артефакт с нитью. Возвращает числовой результат."""
        pass

    def is_broken(self) -> bool:
        return self.__durability <= 0

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name='{self._name}', durability={self.__durability:.1f})"

    def __str__(self) -> str:
        status = "СЛОМАН" if self.is_broken() else f"прочность {self.__durability:.1f}%"
        return f"Артефакт «{self._name}» [{status}]"


class CrystalCore(Artifact):
    """
    Кристальное Ядро: усиливает резонанс нити на коэффициент 1.5.
    Каждая активация снижает прочность на 2.
    """
    AMPLIFIER = 1.5
    WEAR_PER_USE = 2.0

    def __init__(self, name: str = "Кристальное Ядро", durability: float = 100.0):
        super().__init__(name, durability)

    def activate(self, thread: Thread) -> float:
        if self.is_broken():
            return 0.0
        result = thread.frequency * thread.stability * self.AMPLIFIER
        self._reduce_durability(self.WEAR_PER_USE)
        return result

    def __str__(self) -> str:
        return super().__str__() + f" (усиление x{self.AMPLIFIER})"


class RuneMatrix(Artifact):
    """
    Матрица Рун: накапливает нити методом store(), суммирует их энергию при activate().
    """

    def __init__(self, name: str = "Матрица Рун", capacity: int = 5,
                 durability: float = 100.0):
        super().__init__(name, durability)
        self.__capacity = capacity
        self.__stored_threads: List[Thread] = []

    @property
    def capacity(self) -> int:
        return self.__capacity

    @property
    def stored_count(self) -> int:
        return len(self.__stored_threads)

    def store(self, thread: Thread) -> bool:
        """Сохранить нить в матрице. Возвращает True если успешно."""
        if len(self.__stored_threads) >= self.__capacity:
            print(f"  [RuneMatrix] Матрица заполнена ({self.__capacity}/{self.__capacity})!")
            return False
        self.__stored_threads.append(thread)
        return True

    def activate(self, thread: Thread) -> float:
        """Активировать: суммировать энергию всех сохранённых нитей + переданной."""
        if self.is_broken():
            return 0.0
        self._reduce_durability(1.0)
        total = thread.frequency * thread.stability
        for t in self.__stored_threads:
            total += t.frequency * t.stability
        return total

    def __str__(self) -> str:
        return super().__str__() + f" (нитей: {len(self.__stored_threads)}/{self.__capacity})"
