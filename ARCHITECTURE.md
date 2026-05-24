# ARCHITECTURE.md — Кодекс Нитей

## Описание системы

Магическая система «Кодекс Нитей» — программный движок, моделирующий
магию в мире Аркана Прима через принципы ООП.

## UML-диаграмма (текстовая)

```
Thread (инкапсуляция)
├── EnergyThread  (+intensity)
├── FormThread    (+density)
└── TimeThread    (+epoch)

Spell (ABC — абстракция + наследование)
├── WeaveSpell    (bond_strength)
├── CutSpell      (severity)
├── BindSpell     (effect)
├── LegendaryWeaveSpell (extends WeaveSpell + amplifier)
└── CombinedSpell (List[Spell] — Composite)

Artifact (ABC — абстракция)
├── CrystalCore  (amplifier=1.5)
└── RuneMatrix   (capacity, stored_threads[])

Caster
├── name, energy
├── artifact: Artifact
└── __spell_book: Dict[str, Spell]
```

## Принципы ООП

| Принцип | Реализация |
|---|---|
| **Инкапсуляция** | `Thread.__frequency`, `.__stability` — приватные, доступ через `@property` с валидацией |
| **Наследование** | `WeaveSpell → LegendaryWeaveSpell`, `Spell → все заклинания`, `Artifact → CrystalCore/RuneMatrix` |
| **Полиморфизм** | `cast()` по-разному в каждом заклинании; `execute_all()` работает через duck typing |
| **Абстракция** | `Spell(ABC)`, `Artifact(ABC)` — абстрактные методы скрывают детали реализации |
