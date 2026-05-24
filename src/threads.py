"""
Модуль нитей реальности — Кодекс Нитей Аркана Прима.
Демонстрирует принцип инкапсуляции через приватные поля и @property.
"""
import logging

logging.basicConfig(
    filename='error.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


class Thread:
    """
    Базовый класс нити реальности.
    Инкапсуляция: __frequency, __stability, __name скрыты от прямого доступа.
    Доступ только через @property с валидацией.
    """

    def __init__(self, name: str, frequency: float, stability: float):
        self.__name = name
        self.frequency = frequency    # через сеттер с валидацией
        self.stability = stability    # через сеттер с валидацией

    @property
    def name(self) -> str:
        return self.__name

    @property
    def frequency(self) -> float:
        return self.__frequency

    @frequency.setter
    def frequency(self, value: float):
        if not (0.1 <= value <= 999.9):
            logging.error(f"Недопустимая частота нити: {value}. Допустимый диапазон: 0.1–999.9")
            raise ValueError(f"Частота должна быть в диапазоне 0.1–999.9, получено: {value}")
        self.__frequency = value

    @property
    def stability(self) -> float:
        return self.__stability

    @stability.setter
    def stability(self, value: float):
        if not (0.0 <= value <= 1.0):
            logging.error(f"Недопустимая стабильность нити: {value}. Допустимый диапазон: 0.0–1.0")
            raise ValueError(f"Стабильность должна быть в диапазоне 0.0–1.0, получено: {value}")
        self.__stability = value

    def resonate(self, other: 'Thread') -> float:
        """Взаимодействие двух нитей: суммарная энергия с учётом стабильности."""
        return (self.__frequency + other.frequency) * (self.__stability * other.stability)

    def __add__(self, other: 'Thread') -> 'Thread':
        """Перегрузка оператора +: объединение двух нитей."""
        new_name = f"{self.__name}+{other.name}"
        new_freq = min((self.__frequency + other.frequency) / 2, 999.9)
        new_stab = (self.__stability + other.stability) / 2
        return Thread(new_name, new_freq, new_stab)

    def __repr__(self) -> str:
        return (f"Thread(name='{self.__name}', "
                f"frequency={self.__frequency}, stability={self.__stability})")

    def __str__(self) -> str:
        return (f"Нить «{self.__name}»: частота={self.__frequency:.1f}, "
                f"стабильность={self.__stability:.2f}")


class EnergyThread(Thread):
    """
    Нить Энергии — добавляет поле intensity (интенсивность заряда).
    Переопределяет resonate() с учётом интенсивности.
    """

    def __init__(self, name: str, frequency: float, stability: float, intensity: float = 1.0):
        super().__init__(name, frequency, stability)
        if intensity <= 0:
            raise ValueError(f"Интенсивность должна быть > 0, получено: {intensity}")
        self.__intensity = intensity

    @property
    def intensity(self) -> float:
        return self.__intensity

    def resonate(self, other: 'Thread') -> float:
        """Резонанс нити Энергии усилен интенсивностью."""
        base = super().resonate(other)
        return base * self.__intensity

    def __repr__(self) -> str:
        return (f"EnergyThread(name='{self.name}', frequency={self.frequency}, "
                f"stability={self.stability}, intensity={self.__intensity})")

    def __str__(self) -> str:
        return super().__str__() + f", интенсивность={self.__intensity:.2f}"


class FormThread(Thread):
    """
    Нить Формы — добавляет поле density (плотность структуры).
    Переопределяет resonate() с учётом плотности.
    """

    def __init__(self, name: str, frequency: float, stability: float, density: float = 1.0):
        super().__init__(name, frequency, stability)
        if density <= 0:
            raise ValueError(f"Плотность должна быть > 0, получено: {density}")
        self.__density = density

    @property
    def density(self) -> float:
        return self.__density

    def resonate(self, other: 'Thread') -> float:
        """Резонанс нити Формы модифицирован плотностью."""
        base = super().resonate(other)
        return base / self.__density

    def __repr__(self) -> str:
        return (f"FormThread(name='{self.name}', frequency={self.frequency}, "
                f"stability={self.stability}, density={self.__density})")

    def __str__(self) -> str:
        return super().__str__() + f", плотность={self.__density:.2f}"


class TimeThread(Thread):
    """
    Нить Времени — добавляет поле epoch (эпоха, к которой привязана нить).
    Переопределяет resonate() с возрастным коэффициентом.
    """

    def __init__(self, name: str, frequency: float, stability: float, epoch: int = 1):
        super().__init__(name, frequency, stability)
        if epoch < 1:
            raise ValueError(f"Эпоха должна быть >= 1, получено: {epoch}")
        self.__epoch = epoch

    @property
    def epoch(self) -> int:
        return self.__epoch

    def resonate(self, other: 'Thread') -> float:
        """Резонанс нити Времени усилен возрастом эпохи."""
        base = super().resonate(other)
        return base * (1 + self.__epoch * 0.1)

    def __repr__(self) -> str:
        return (f"TimeThread(name='{self.name}', frequency={self.frequency}, "
                f"stability={self.stability}, epoch={self.__epoch})")

    def __str__(self) -> str:
        return super().__str__() + f", эпоха={self.__epoch}"
