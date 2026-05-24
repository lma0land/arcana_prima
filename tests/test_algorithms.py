"""
Автотесты для Кодекса Нитей (Часть 2).
Покрывает: threads.py, spells.py, artifacts.py, caster.py
Использует: pytest, unittest.mock, logging
"""
import pytest
import logging
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from unittest.mock import patch, MagicMock, call
from src.threads import Thread, EnergyThread, FormThread, TimeThread
from src.spells import (Spell, WeaveSpell, CutSpell, BindSpell,
                        LegendaryWeaveSpell, CombinedSpell,
                        execute_all, Rarity)
from src.artifacts import CrystalCore, RuneMatrix
from src.caster import Caster


# ═══════════════════════════════════════════════════
#   ФИКСТУРЫ
# ═══════════════════════════════════════════════════

@pytest.fixture
def basic_thread():
    return Thread("Базовая", frequency=100.0, stability=0.8)

@pytest.fixture
def energy_thread():
    return EnergyThread("Энергетическая", frequency=150.0, stability=0.9, intensity=2.0)

@pytest.fixture
def form_thread():
    return FormThread("Форменная", frequency=80.0, stability=0.7, density=1.5)

@pytest.fixture
def time_thread():
    return TimeThread("Временная", frequency=50.0, stability=0.6, epoch=5)

@pytest.fixture
def weave_spell():
    return WeaveSpell("Малое Плетение", cost=10.0, bond_strength=1.5)

@pytest.fixture
def cut_spell():
    return CutSpell("Тихий Разрыв", cost=8.0, severity=0.1)

@pytest.fixture
def bind_spell():
    return BindSpell("Оковы", cost=12.0, effect="заморозка")

@pytest.fixture
def legendary_spell():
    return LegendaryWeaveSpell("Великое Плетение", cost=30.0, bond_strength=5.0)

@pytest.fixture
def crystal_core():
    return CrystalCore("Ядро", durability=100.0)

@pytest.fixture
def rune_matrix():
    return RuneMatrix("Матрица", capacity=3, durability=100.0)

@pytest.fixture
def caster_full(weave_spell, cut_spell, crystal_core):
    c = Caster("Тестовый Маг", energy=100.0, artifact=crystal_core)
    c.learn(weave_spell)
    c.learn(cut_spell)
    return c

@pytest.fixture
def caster_empty():
    return Caster("Пустой Маг", energy=50.0)


# ═══════════════════════════════════════════════════
#   ТЕСТЫ: Thread — Инкапсуляция
# ═══════════════════════════════════════════════════

class TestThread:
    """Тесты базового класса Thread."""

    def test_thread_creates_with_valid_values(self, basic_thread):
        assert basic_thread.name == "Базовая"
        assert basic_thread.frequency == 100.0
        assert basic_thread.stability == 0.8

    def test_thread_raises_on_frequency_too_low(self):
        with pytest.raises(ValueError, match="(?i)частота"):
            Thread("Плохая", frequency=0.0, stability=0.5)

    def test_thread_raises_on_frequency_too_high(self):
        with pytest.raises(ValueError, match="(?i)частота"):
            Thread("Плохая", frequency=1000.0, stability=0.5)

    def test_thread_raises_on_stability_below_zero(self):
        with pytest.raises(ValueError, match="(?i)стабильность"):
            Thread("Плохая", frequency=50.0, stability=-0.1)

    def test_thread_raises_on_stability_above_one(self):
        with pytest.raises(ValueError, match="(?i)стабильность"):
            Thread("Плохая", frequency=50.0, stability=1.1)

    def test_thread_boundary_values_valid(self):
        t_min = Thread("Мин", frequency=0.1, stability=0.0)
        t_max = Thread("Макс", frequency=999.9, stability=1.0)
        assert t_min.frequency == 0.1
        assert t_max.frequency == 999.9

    def test_thread_resonate_returns_float(self, basic_thread):
        other = Thread("Другая", frequency=50.0, stability=0.5)
        result = basic_thread.resonate(other)
        assert isinstance(result, float)
        assert result >= 0

    def test_thread_resonate_formula(self):
        t1 = Thread("A", frequency=100.0, stability=0.5)
        t2 = Thread("B", frequency=100.0, stability=0.5)
        expected = (100.0 + 100.0) * (0.5 * 0.5)
        assert t1.resonate(t2) == pytest.approx(expected)

    def test_thread_add_operator(self, basic_thread, form_thread):
        combined = basic_thread + form_thread
        assert isinstance(combined, Thread)
        assert "+" in combined.name

    def test_thread_frequency_setter_updates_value(self, basic_thread):
        basic_thread.frequency = 200.0
        assert basic_thread.frequency == 200.0

    def test_thread_stability_setter_updates_value(self, basic_thread):
        basic_thread.stability = 0.3
        assert basic_thread.stability == 0.3

    def test_thread_str_contains_name(self, basic_thread):
        assert "Базовая" in str(basic_thread)

    def test_thread_repr_contains_class(self, basic_thread):
        assert "Thread" in repr(basic_thread)

    def test_thread_private_field_not_accessible(self, basic_thread):
        """Приватные поля недоступны напрямую (name mangling)."""
        with pytest.raises(AttributeError):
            _ = basic_thread.__frequency  # noqa

    def test_thread_logging_on_invalid_frequency(self, caplog):
        """При ошибке записывается лог."""
        with pytest.raises(ValueError):
            with patch('src.threads.logging') as mock_log:
                t = Thread("Тест", frequency=-5.0, stability=0.5)
                mock_log.error.assert_called_once()


# ═══════════════════════════════════════════════════
#   ТЕСТЫ: EnergyThread
# ═══════════════════════════════════════════════════

class TestEnergyThread:
    def test_creates_with_intensity(self, energy_thread):
        assert energy_thread.intensity == 2.0

    def test_raises_on_non_positive_intensity(self):
        with pytest.raises(ValueError):
            EnergyThread("E", 100.0, 0.5, intensity=0.0)

    def test_resonate_amplified_by_intensity(self):
        e = EnergyThread("E", 100.0, 0.5, intensity=2.0)
        base_thread = Thread("B", 100.0, 0.5)
        result = e.resonate(base_thread)
        expected_base = (100.0 + 100.0) * (0.5 * 0.5)
        assert result == pytest.approx(expected_base * 2.0)

    def test_str_contains_intensity(self, energy_thread):
        assert "интенсивность" in str(energy_thread)


# ═══════════════════════════════════════════════════
#   ТЕСТЫ: FormThread
# ═══════════════════════════════════════════════════

class TestFormThread:
    def test_creates_with_density(self, form_thread):
        assert form_thread.density == 1.5

    def test_raises_on_non_positive_density(self):
        with pytest.raises(ValueError):
            FormThread("F", 80.0, 0.5, density=-1.0)

    def test_resonate_divided_by_density(self):
        f = FormThread("F", 100.0, 0.5, density=2.0)
        base_thread = Thread("B", 100.0, 0.5)
        result = f.resonate(base_thread)
        expected_base = (100.0 + 100.0) * (0.5 * 0.5)
        assert result == pytest.approx(expected_base / 2.0)


# ═══════════════════════════════════════════════════
#   ТЕСТЫ: TimeThread
# ═══════════════════════════════════════════════════

class TestTimeThread:
    def test_creates_with_epoch(self, time_thread):
        assert time_thread.epoch == 5

    def test_raises_on_zero_epoch(self):
        with pytest.raises(ValueError):
            TimeThread("T", 50.0, 0.5, epoch=0)

    def test_resonate_increased_by_epoch(self):
        t = TimeThread("T", 100.0, 0.5, epoch=1)
        base_thread = Thread("B", 100.0, 0.5)
        result = t.resonate(base_thread)
        expected_base = (100.0 + 100.0) * (0.5 * 0.5)
        assert result == pytest.approx(expected_base * 1.1)


# ═══════════════════════════════════════════════════
#   ТЕСТЫ: Spells — Наследование и полиморфизм
# ═══════════════════════════════════════════════════

class TestWeaveSpell:
    def test_cast_reduces_caster_energy(self, weave_spell):
        caster = Caster("Маг", energy=100.0)
        weave_spell.cast(caster, "Цель")
        assert caster.energy == pytest.approx(90.0)

    def test_cast_insufficient_energy(self, weave_spell):
        caster = Caster("Маг", energy=5.0)
        result = weave_spell.cast(caster, "Цель")
        assert "Недостаточно" in result
        assert caster.energy == 5.0  # Энергия не изменилась

    def test_describe_returns_string(self, weave_spell):
        desc = weave_spell.describe()
        assert isinstance(desc, str)
        assert len(desc) > 0

    def test_cast_result_contains_target(self, weave_spell):
        caster = Caster("Маг", energy=100.0)
        result = weave_spell.cast(caster, "МояЦель")
        assert "МояЦель" in result


class TestCutSpell:
    def test_cast_reduces_energy(self, cut_spell):
        caster = Caster("Маг", energy=100.0)
        cut_spell.cast(caster, "Цель")
        assert caster.energy == pytest.approx(92.0)

    def test_describe_mentions_severity(self, cut_spell):
        assert "0.1" in cut_spell.describe()


class TestBindSpell:
    def test_cast_applies_effect(self, bind_spell):
        caster = Caster("Маг", energy=100.0)
        result = bind_spell.cast(caster, "Цель")
        assert "заморозка" in result

    def test_describe_mentions_effect(self, bind_spell):
        assert "заморозка" in bind_spell.describe()


class TestLegendaryWeaveSpell:
    def test_rarity_is_legendary(self, legendary_spell):
        assert legendary_spell.rarity == Rarity.LEGENDARY

    def test_cast_calls_super(self, legendary_spell):
        caster = Caster("Маг", energy=200.0)
        result = legendary_spell.cast(caster, "Цель")
        assert "ЛЕГЕНДАРНЫЙ" in result

    def test_legendary_greater_than_common(self, legendary_spell, weave_spell):
        assert legendary_spell > weave_spell

    def test_common_not_greater_than_legendary(self, weave_spell, legendary_spell):
        assert not (weave_spell > legendary_spell)

    def test_cast_insufficient_energy(self, legendary_spell):
        caster = Caster("Маг", energy=5.0)
        result = legendary_spell.cast(caster, "Цель")
        assert "Недостаточно" in result


class TestCombinedSpell:
    def test_combined_cost_is_sum(self, weave_spell, cut_spell):
        combo = CombinedSpell("Комбо", [weave_spell, cut_spell])
        assert combo.cost == weave_spell.cost + cut_spell.cost

    def test_combined_cast_calls_all(self, weave_spell, cut_spell):
        combo = CombinedSpell("Комбо", [weave_spell, cut_spell])
        caster = Caster("Маг", energy=200.0)
        result = combo.cast(caster, "Цель")
        assert "Комбо" in result

    def test_describe_lists_spells(self, weave_spell, cut_spell):
        combo = CombinedSpell("Комбо", [weave_spell, cut_spell])
        desc = combo.describe()
        assert weave_spell.name in desc
        assert cut_spell.name in desc


class TestExecuteAll:
    def test_execute_all_calls_each_spell(self, weave_spell, cut_spell):
        caster = Caster("Маг", energy=200.0)
        initial_energy = caster.energy
        execute_all([weave_spell, cut_spell], caster, "Цель")
        assert caster.energy < initial_energy

    def test_execute_all_with_empty_list(self, capsys):
        caster = Caster("Маг", energy=100.0)
        execute_all([], caster, "Цель")
        captured = capsys.readouterr()
        assert "0 заклинаний" in captured.out


# ═══════════════════════════════════════════════════
#   ТЕСТЫ: Artifacts — Абстракция
# ═══════════════════════════════════════════════════

class TestCrystalCore:
    def test_activate_returns_float(self, crystal_core, basic_thread):
        result = crystal_core.activate(basic_thread)
        assert isinstance(result, float)

    def test_activate_applies_amplifier(self, crystal_core):
        thread = Thread("T", 100.0, 1.0)
        result = crystal_core.activate(thread)
        assert result == pytest.approx(100.0 * 1.0 * CrystalCore.AMPLIFIER)

    def test_activate_reduces_durability(self, crystal_core, basic_thread):
        initial = crystal_core.durability
        crystal_core.activate(basic_thread)
        assert crystal_core.durability == pytest.approx(initial - CrystalCore.WEAR_PER_USE)

    def test_broken_artifact_returns_zero(self, basic_thread):
        core = CrystalCore("Ядро", durability=0.0)
        assert core.activate(basic_thread) == 0.0

    def test_is_broken_when_durability_zero(self):
        core = CrystalCore("Ядро", durability=0.0)
        assert core.is_broken()

    def test_not_broken_when_durability_positive(self, crystal_core):
        assert not crystal_core.is_broken()

    def test_str_contains_amplifier(self, crystal_core):
        assert "1.5" in str(crystal_core)


class TestRuneMatrix:
    def test_store_increases_count(self, rune_matrix, basic_thread):
        rune_matrix.store(basic_thread)
        assert rune_matrix.stored_count == 1

    def test_store_returns_true_on_success(self, rune_matrix, basic_thread):
        assert rune_matrix.store(basic_thread) is True

    def test_store_returns_false_when_full(self, rune_matrix):
        for i in range(3):
            rune_matrix.store(Thread(f"T{i}", 50.0, 0.5))
        result = rune_matrix.store(Thread("Extra", 50.0, 0.5))
        assert result is False

    def test_activate_sums_stored_threads(self, rune_matrix):
        t1 = Thread("T1", 100.0, 1.0)
        t2 = Thread("T2", 50.0, 1.0)
        rune_matrix.store(t1)
        result = rune_matrix.activate(t2)
        # t2: 50*1 + t1: 100*1 = 150
        assert result == pytest.approx(150.0)

    def test_broken_matrix_returns_zero(self, basic_thread):
        matrix = RuneMatrix("M", durability=0.0)
        assert matrix.activate(basic_thread) == 0.0

    def test_capacity_property(self, rune_matrix):
        assert rune_matrix.capacity == 3


# ═══════════════════════════════════════════════════
#   ТЕСТЫ: Caster
# ═══════════════════════════════════════════════════

class TestCaster:
    def test_learn_adds_spell(self, caster_empty, weave_spell):
        caster_empty.learn(weave_spell)
        assert len(caster_empty) == 1

    def test_forget_removes_spell(self, caster_full, weave_spell):
        initial = len(caster_full)
        caster_full.forget(weave_spell.name)
        assert len(caster_full) == initial - 1

    def test_forget_returns_false_for_unknown(self, caster_empty):
        result = caster_empty.forget("Несуществующее")
        assert result is False

    def test_cast_known_spell(self, caster_full):
        result = caster_full.cast("Малое Плетение", "Цель")
        assert isinstance(result, str)

    def test_cast_unknown_spell_returns_message(self, caster_empty):
        result = caster_empty.cast("Несуществует", "Цель")
        assert "не изучено" in result

    def test_len_returns_spell_count(self, caster_full):
        assert len(caster_full) == 2

    def test_equip_sets_artifact(self, caster_empty, crystal_core):
        caster_empty.equip(crystal_core)
        assert caster_empty.artifact is crystal_core

    def test_equip_warns_on_replace(self, caster_full, rune_matrix, capsys):
        caster_full.equip(rune_matrix)
        captured = capsys.readouterr()
        assert "Внимание" in captured.out or "⚠️" in captured.out

    def test_has_spell_true(self, caster_full):
        assert caster_full.has_spell("Малое Плетение")

    def test_has_spell_false(self, caster_full):
        assert not caster_full.has_spell("Нет такого")

    def test_get_spells_returns_list(self, caster_full):
        spells = caster_full.get_spells()
        assert isinstance(spells, list)
        assert len(spells) == 2

    def test_str_contains_name(self, caster_full):
        assert "Тестовый Маг" in str(caster_full)


# ═══════════════════════════════════════════════════
#   ТЕСТЫ: Mock — Задание 3
# ═══════════════════════════════════════════════════

class TestMocks:
    def test_mock_patch_crystal_core_activate(self, crystal_core, basic_thread):
        """patch заменяет реальный метод activate мок-объектом."""
        with patch.object(crystal_core, 'activate', return_value=99.9) as mock_activate:
            result = crystal_core.activate(basic_thread)
            assert result == 99.9
            mock_activate.assert_called_once_with(basic_thread)

    def test_magic_mock_spell_called_with_args(self):
        """MagicMock: проверяем что cast() вызван с нужными аргументами."""
        mock_spell = MagicMock()
        mock_spell.cast.return_value = "Тест пройден"
        caster = Caster("Маг", energy=100.0)

        result = mock_spell.cast(caster, "МояЦель")

        assert result == "Тест пройден"
        mock_spell.cast.assert_called_once_with(caster, "МояЦель")

    def test_side_effect_raises_exception(self, crystal_core):
        """side_effect: активация артефакта бросает исключение."""
        with patch.object(crystal_core, 'activate',
                          side_effect=RuntimeError("Ядро взорвалось!")):
            with pytest.raises(RuntimeError, match="Ядро взорвалось"):
                crystal_core.activate(Thread("T", 50.0, 0.5))

    def test_logging_called_on_invalid_thread(self):
        """Проверяем, что при ValueError логгер записывает ошибку."""
        with patch('src.threads.logging') as mock_logging:
            with pytest.raises(ValueError):
                Thread("Плохая", frequency=-1.0, stability=0.5)
            mock_logging.error.assert_called_once()

    def test_mock_multiple_calls_tracked(self):
        """MagicMock отслеживает несколько вызовов."""
        mock_artifact = MagicMock()
        mock_artifact.activate.return_value = 42.0

        thread = Thread("T", 50.0, 0.5)
        for _ in range(3):
            mock_artifact.activate(thread)

        assert mock_artifact.activate.call_count == 3
