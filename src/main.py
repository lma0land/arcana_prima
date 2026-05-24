"""
Демонстрационный сценарий «Кодекс Нитей».
Объединяет все модули, показывает все 4 принципа ООП.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.threads import Thread, EnergyThread, FormThread, TimeThread
from src.spells import (WeaveSpell, CutSpell, BindSpell,
                        LegendaryWeaveSpell, CombinedSpell,
                        execute_all, Rarity)
from src.artifacts import CrystalCore, RuneMatrix
from src.caster import Caster


def divider(title: str = ""):
    line = "═" * 60
    if title:
        print(f"\n{line}")
        print(f"  {title}")
        print(line)
    else:
        print(line)


def main():
    divider("⚗️  КОДЕКС НИТЕЙ — АРКАНА ПРИМА")

    # ── 1. ИНКАПСУЛЯЦИЯ: создание нитей ──────────────────────────
    divider("1. ИНКАПСУЛЯЦИЯ — Создание нитей")

    energy_thread = EnergyThread("Нить-Э", frequency=144.0, stability=0.9, intensity=2.5)
    form_thread = FormThread("Нить-Ф", frequency=88.0, stability=0.7, density=1.2)
    time_thread = TimeThread("Нить-В", frequency=33.0, stability=0.5, epoch=7)

    print(energy_thread)
    print(form_thread)
    print(time_thread)

    # Демонстрация перегрузки оператора +
    combined_thread = energy_thread + form_thread
    print(f"\nОбъединение: {combined_thread}")
    print(f"Резонанс Э+Ф: {energy_thread.resonate(form_thread):.2f}")

    # Проверка валидации
    print("\nПроверка валидации (ожидается ValueError):")
    try:
        bad_thread = Thread("Плохая", frequency=-10.0, stability=0.5)
    except ValueError as e:
        print(f"  ✓ Поймано: {e}")

    # ── 2. НАСЛЕДОВАНИЕ: иерархия заклинаний ─────────────────────
    divider("2. НАСЛЕДОВАНИЕ — Иерархия заклинаний")

    # Заклинания Архимага Варна
    varn_weave = LegendaryWeaveSpell("Великое Плетение", cost=30, bond_strength=5.0, amplifier=3.0)
    varn_bind = BindSpell("Кандалы Вечности", cost=20, effect="полная скованность", rarity=Rarity.RARE)
    varn_combo = CombinedSpell("Финальная Буря", [
        WeaveSpell("Плетение-1", cost=5, bond_strength=1.5),
        CutSpell("Разрыв-1", cost=5, severity=0.2),
    ])

    # Заклинания ученицы Сел
    sel_weave = WeaveSpell("Малое Плетение", cost=8, bond_strength=1.0)
    sel_cut = CutSpell("Тихий Разрыв", cost=6, severity=0.05)

    print("Заклинания Варна:")
    for s in [varn_weave, varn_bind, varn_combo]:
        print(f"  {s}")

    # MRO
    print(f"\nMRO LegendaryWeaveSpell:")
    print("  " + " → ".join(c.__name__ for c in LegendaryWeaveSpell.__mro__))

    # ── 3. АБСТРАКЦИЯ: создание кастеров ─────────────────────────
    divider("3. АБСТРАКЦИЯ — Нитяры и артефакты")

    rune_matrix = RuneMatrix("Матрица Рун Варна", capacity=3)
    crystal_core = CrystalCore("Кристальное Ядро Сел")

    # Варн
    varn = Caster("Архимаг Варн", energy=200.0)
    varn.equip(rune_matrix)
    rune_matrix.store(energy_thread)
    rune_matrix.store(time_thread)

    varn.learn(varn_weave)
    varn.learn(varn_bind)
    varn.learn(varn_combo)

    # Сел
    sel = Caster("Ученица Сел", energy=40.0)
    sel.equip(crystal_core)
    sel.learn(sel_weave)
    sel.learn(sel_cut)

    # Замена артефакта (должно выдать предупреждение)
    print("\nПопытка замены артефакта Сел:")
    temp_artifact = CrystalCore("Временный Кристалл")
    sel.equip(temp_artifact)
    sel.equip(crystal_core)  # Возвращаем обратно

    # ── 4. ПОЛИМОРФИЗМ: дуэль ─────────────────────────────────────
    divider("4. ПОЛИМОРФИЗМ — Дуэль Нитяров")

    print("\n⚔️  Варн атакует Сел:")
    print(varn.cast("Великое Плетение", sel.name))
    print(varn.cast("Кандалы Вечности", sel.name))
    print(varn.cast("Финальная Буря", sel.name))

    print(f"\n⚔️  Сел отвечает Варну:")
    print(sel.cast("Малое Плетение", varn.name))
    print(sel.cast("Тихий Разрыв", varn.name))

    # Duck typing: execute_all со смешанным списком
    print("\n🌀 execute_all — полиморфный вызов:")
    mixed_spells = [sel_weave, sel_cut, varn_weave, varn_combo]
    execute_all(mixed_spells, varn, "Манекен")

    # Сравнение заклинаний через перегруженный оператор >
    print(f"Легендарное > Обычное? {varn_weave > sel_weave}")
    print(f"Обычное > Легендарное? {sel_weave > varn_weave}")

    # ── 5. ИТОГОВЫЙ ОТЧЁТ ─────────────────────────────────────────
    divider("5. ИТОГОВЫЙ ОТЧЁТ ДВИЖКА")

    for caster in [varn, sel]:
        print(f"\n{caster}")
        print(f"  Количество заклинаний (len): {len(caster)}")
        if caster.artifact:
            print(f"  Состояние артефакта: {caster.artifact}")
            # Активация артефакта с нитью
            result = caster.artifact.activate(energy_thread)
            print(f"  Активация артефакта: {result:.2f}")

    divider("✅  Демонстрация завершена")


if __name__ == "__main__":
    main()
