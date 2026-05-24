"""
Модуль Нитяра (Caster) — Кодекс Нитей.
Демонстрирует абстракцию и управление заклинаниями.
"""
from typing import Optional, Dict
from src.artifacts import Artifact


class Caster:
    """
    Нитяр — маг, владеющий заклинаниями и артефактом.
    Приватное поле __spell_book скрыто, доступ через методы.
    """

    def __init__(self, name: str, energy: float, artifact: Optional[Artifact] = None):
        self.name = name
        self.energy = energy
        self.artifact = artifact
        self.__spell_book: Dict[str, object] = {}

    def learn(self, spell) -> None:
        """Добавить заклинание в книгу."""
        self.__spell_book[spell.name] = spell
        print(f"  [{self.name}] Выучено: «{spell.name}»")

    def forget(self, spell_name: str) -> bool:
        """Удалить заклинание из книги. Возвращает True если успешно."""
        if spell_name in self.__spell_book:
            del self.__spell_book[spell_name]
            print(f"  [{self.name}] Забыто: «{spell_name}»")
            return True
        print(f"  [{self.name}] Заклинание «{spell_name}» не найдено в книге.")
        return False

    def cast(self, spell_name: str, target: str) -> str:
        """Применить заклинание из книги по имени."""
        if spell_name not in self.__spell_book:
            return f"[{self.name}] Заклинание «{spell_name}» не изучено!"
        spell = self.__spell_book[spell_name]
        return spell.cast(self, target)

    def equip(self, artifact: Artifact) -> None:
        """Экипировать артефакт. Предупреждает если уже экипирован."""
        if self.artifact is not None:
            print(f"  ⚠️  [{self.name}] Внимание: артефакт «{self.artifact.name}» "
                  f"будет заменён на «{artifact.name}»!")
        self.artifact = artifact
        print(f"  [{self.name}] Экипирован: {artifact.name}")

    def get_spells(self) -> list:
        """Список всех изученных заклинаний."""
        return list(self.__spell_book.values())

    def has_spell(self, spell_name: str) -> bool:
        return spell_name in self.__spell_book

    def __len__(self) -> int:
        """Количество заклинаний в книге."""
        return len(self.__spell_book)

    def __repr__(self) -> str:
        return f"Caster(name='{self.name}', energy={self.energy}, spells={len(self)})"

    def __str__(self) -> str:
        artifact_str = str(self.artifact) if self.artifact else "нет"
        return (f"Нитяр «{self.name}»: энергия={self.energy:.1f}, "
                f"заклинаний={len(self)}, артефакт={artifact_str}")
