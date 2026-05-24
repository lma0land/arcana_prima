"""
Модуль заклинаний Кодекса Нитей.
Демонстрирует принципы наследования и полиморфизма.
"""
from abc import ABC, abstractmethod
from enum import Enum
from typing import List


class Rarity(Enum):
    """Редкость заклинания."""
    COMMON = "Обычное"
    RARE = "Редкое"
    LEGENDARY = "Легендарное"


class Spell(ABC):
    """
    Абстрактный базовый класс всех заклинаний.
    Наследование: все конкретные заклинания наследуются от Spell.
    Абстрактные методы cast() и describe() обязательны для реализации.
    """

    def __init__(self, name: str, cost: float, rarity: Rarity = Rarity.COMMON):
        self.name = name
        self.cost = cost
        self.rarity = rarity

    @abstractmethod
    def cast(self, caster, target: str) -> str:
        """Применить заклинание. Обязательно реализовать в потомке."""
        pass

    @abstractmethod
    def describe(self) -> str:
        """Описание заклинания. Обязательно реализовать в потомке."""
        pass

    def __gt__(self, other: 'Spell') -> bool:
        """Сравнение заклинаний по редкости и стоимости."""
        rarity_order = {Rarity.COMMON: 0, Rarity.RARE: 1, Rarity.LEGENDARY: 2}
        if rarity_order[self.rarity] != rarity_order[other.rarity]:
            return rarity_order[self.rarity] > rarity_order[other.rarity]
        return self.cost > other.cost

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name='{self.name}', cost={self.cost}, rarity={self.rarity.value})"

    def __str__(self) -> str:
        return f"«{self.name}» [{self.rarity.value}] (стоимость: {self.cost})"


class WeaveSpell(Spell):
    """
    Заклинание Плетения: создаёт новую связь между объектами.
    Уменьшает энергию кастера на cost.
    """

    def __init__(self, name: str, cost: float, bond_strength: float = 1.0,
                 rarity: Rarity = Rarity.COMMON):
        super().__init__(name, cost, rarity)
        self.bond_strength = bond_strength

    def cast(self, caster, target: str) -> str:
        if caster.energy < self.cost:
            return f"[{caster.name}] Недостаточно энергии для «{self.name}»!"
        caster.energy -= self.cost
        return (f"[{caster.name}] плетёт «{self.name}» → {target}. "
                f"Связь {self.bond_strength:.1f}x создана. Энергия: {caster.energy:.1f}")

    def describe(self) -> str:
        return (f"Заклинание Плетения «{self.name}»: создаёт связь силой {self.bond_strength}. "
                f"Стоимость: {self.cost}. Редкость: {self.rarity.value}.")


class CutSpell(Spell):
    """
    Заклинание Разрыва: снижает стабильность цели на severity.
    """

    def __init__(self, name: str, cost: float, severity: float = 0.1,
                 rarity: Rarity = Rarity.COMMON):
        super().__init__(name, cost, rarity)
        self.severity = severity

    def cast(self, caster, target: str) -> str:
        if caster.energy < self.cost:
            return f"[{caster.name}] Недостаточно энергии для «{self.name}»!"
        caster.energy -= self.cost
        return (f"[{caster.name}] разрывает нить «{self.name}» → {target}. "
                f"Стабильность -{self.severity:.2f}. Энергия: {caster.energy:.1f}")

    def describe(self) -> str:
        return (f"Заклинание Разрыва «{self.name}»: снижает стабильность на {self.severity}. "
                f"Стоимость: {self.cost}. Редкость: {self.rarity.value}.")


class BindSpell(Spell):
    """
    Заклинание Оков: накладывает постоянный эффект на цель.
    """

    def __init__(self, name: str, cost: float, effect: str = "скованность",
                 rarity: Rarity = Rarity.COMMON):
        super().__init__(name, cost, rarity)
        self.effect = effect

    def cast(self, caster, target: str) -> str:
        if caster.energy < self.cost:
            return f"[{caster.name}] Недостаточно энергии для «{self.name}»!"
        caster.energy -= self.cost
        return (f"[{caster.name}] накладывает «{self.name}» → {target}. "
                f"Эффект: «{self.effect}». Энергия: {caster.energy:.1f}")

    def describe(self) -> str:
        return (f"Заклинание Оков «{self.name}»: эффект «{self.effect}». "
                f"Стоимость: {self.cost}. Редкость: {self.rarity.value}.")


class LegendaryWeaveSpell(WeaveSpell):
    """
    Легендарное заклинание Плетения.
    Наследует WeaveSpell, вызывает super().cast() и усиливает эффект.
    MRO: LegendaryWeaveSpell -> WeaveSpell -> Spell -> ABC -> object
    """

    def __init__(self, name: str, cost: float, bond_strength: float = 3.0,
                 amplifier: float = 2.0):
        # Вызов super().__init__() обязателен для корректной инициализации
        super().__init__(name, cost, bond_strength, Rarity.LEGENDARY)
        self.amplifier = amplifier

    def cast(self, caster, target: str) -> str:
        base_result = super().cast(caster, target)
        if "Недостаточно" in base_result:
            return base_result
        return (base_result + f" ✦ ЛЕГЕНДАРНЫЙ РЕЗОНАНС x{self.amplifier}! "
                f"Мощь сокрушительная.")

    def describe(self) -> str:
        return (f"ЛЕГЕНДАРНОЕ Заклинание Плетения «{self.name}»: "
                f"связь {self.bond_strength}x, усилитель x{self.amplifier}. "
                f"Стоимость: {self.cost}.")


# MRO для LegendaryWeaveSpell:
# LegendaryWeaveSpell -> WeaveSpell -> Spell -> ABC -> object
# Python ищет методы сначала в LegendaryWeaveSpell, затем в WeaveSpell и т.д.
# Это позволяет super().cast() корректно вызывать родительскую реализацию.


class CombinedSpell(Spell):
    """
    Паттерн Composite: объединяет несколько заклинаний в одно.
    Полиморфизм: CombinedSpell работает как обычное заклинание.
    """

    def __init__(self, name: str, spells: List[Spell]):
        total_cost = sum(s.cost for s in spells)
        max_rarity = max(spells, key=lambda s: list(Rarity).index(s.rarity)).rarity
        super().__init__(name, total_cost, max_rarity)
        self.__spells = spells

    def cast(self, caster, target: str) -> str:
        results = [f"=== Комбо «{self.name}» ==="]
        for spell in self.__spells:
            results.append(spell.cast(caster, target))
        return "\n".join(results)

    def describe(self) -> str:
        spells_desc = ", ".join(s.name for s in self.__spells)
        return (f"Комбо-заклинание «{self.name}»: [{spells_desc}]. "
                f"Суммарная стоимость: {self.cost}. Редкость: {self.rarity.value}.")


def execute_all(spells: List, caster, target: str) -> None:
    """
    Полиморфная функция: принимает любой список объектов с методом cast().
    Демонстрация duck typing — не проверяет isinstance().
    """
    print(f"\n--- execute_all: {len(spells)} заклинаний ---")
    for spell in spells:
        result = spell.cast(caster, target)
        print(result)
    print("--- Выполнено ---\n")
