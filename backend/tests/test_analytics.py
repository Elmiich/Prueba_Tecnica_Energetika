"""Level A unit tests: controlled synthetic data for business rules and edge cases."""

from __future__ import annotations

from datetime import datetime, timedelta

import pytest

from app.analytics import (
    compute_equipment_summary,
    detect_all_events,
    detect_equipment_events,
)
from app.models import Equipment, Reading


def _make_equipment(
    equipo_id: str = "EQ_TEST",
    local: str = "Local Test",
    nombre: str = "Vitrina Test",
    tipo: str = "refrigerado",
    limite_c: float = 8.0,
) -> Equipment:
    return Equipment(
        equipo_id=equipo_id,
        local=local,
        nombre=nombre,
        tipo=tipo,
        limite_c=limite_c,
    )


def _make_readings(
    temperatures: list[float],
    *,
    equipo_id: str = "EQ_TEST",
    start_time: str = "2026-12-15 10:00:00",
    step_minutes: int = 5,
) -> list[Reading]:
    base = datetime.strptime(start_time, "%Y-%m-%d %H:%M:%S")
    readings: list[Reading] = []
    for idx, temp in enumerate(temperatures):
        ts = base + timedelta(minutes=idx * step_minutes)
        readings.append(
            Reading(
                fecha_hora=ts.strftime("%Y-%m-%d %H:%M:%S"),
                timestamp=ts,
                equipo_id=equipo_id,
                temperatura_c=temp,
            )
        )
    return readings


def test_temperature_equal_to_limit_does_not_trigger_event() -> None:
    eq = _make_equipment(limite_c=8.0)
    readings = _make_readings([7.5, 8.0, 8.0, 7.9])

    events = detect_equipment_events(eq, readings)

    assert events == []


def test_negative_limit_equal_and_strictly_above() -> None:
    eq = _make_equipment(tipo="congelado", limite_c=-15.0)
    # -15.0 is within limit; -14.99 is strictly above -15.0
    readings = _make_readings([-16.0, -15.0, -14.99, -15.0, -16.5])

    events = detect_equipment_events(eq, readings)

    assert len(events) == 1
    assert events[0].inicio == "2026-12-15 10:10:00"
    assert events[0].fin == "2026-12-15 10:15:00"
    assert events[0].duracion_minutos == pytest.approx(5.0, abs=1e-6)
    assert events[0].estado == "cerrado"


def test_single_reading_above_limit() -> None:
    eq = _make_equipment(limite_c=8.0)
    readings = _make_readings([4.0, 8.5, 6.0])

    events = detect_equipment_events(eq, readings)

    assert len(events) == 1
    event = events[0]
    assert event.inicio == "2026-12-15 10:05:00"
    assert event.fin == "2026-12-15 10:10:00"
    assert event.duracion_minutos == pytest.approx(5.0, abs=1e-6)
    assert event.estado == "cerrado"


def test_consecutive_high_readings_form_single_event() -> None:
    eq = _make_equipment(limite_c=8.0)
    # 4 consecutive readings above 8.0 -> 20 minutes until return at 10:25:00
    readings = _make_readings([5.0, 8.1, 9.2, 9.8, 8.4, 7.8, 5.1])

    events = detect_equipment_events(eq, readings)

    assert len(events) == 1
    event = events[0]
    assert event.inicio == "2026-12-15 10:05:00"
    assert event.fin == "2026-12-15 10:25:00"
    assert event.duracion_minutos == pytest.approx(20.0, abs=1e-6)
    assert event.estado == "cerrado"


def test_multiple_separated_events_on_same_equipment() -> None:
    eq = _make_equipment(limite_c=8.0)
    # Event 1: 10:05 -> 10:15 (10 min), returns exactly to 8.0 at 10:15
    # Event 2: 10:20 -> 10:35 (15 min)
    readings = _make_readings([5.0, 8.5, 9.0, 8.0, 8.2, 8.7, 9.1, 7.5])

    events = detect_equipment_events(eq, readings)

    assert len(events) == 2
    assert events[0].inicio == "2026-12-15 10:05:00"
    assert events[0].fin == "2026-12-15 10:15:00"
    assert events[0].duracion_minutos == pytest.approx(10.0, abs=1e-6)
    assert events[0].estado == "cerrado"

    assert events[1].inicio == "2026-12-15 10:20:00"
    assert events[1].fin == "2026-12-15 10:35:00"
    assert events[1].duracion_minutos == pytest.approx(15.0, abs=1e-6)
    assert events[1].estado == "cerrado"


def test_open_event_without_return_reading_does_not_invent_end_time() -> None:
    eq = _make_equipment(limite_c=8.0)
    readings = _make_readings([5.0, 7.9, 8.3, 9.1, 9.5], start_time="2026-12-15 23:35:00")

    events = detect_equipment_events(eq, readings)

    assert len(events) == 1
    event = events[0]
    assert event.inicio == "2026-12-15 23:45:00"
    assert event.fin is None
    assert event.duracion_minutos is None
    assert event.estado == "abierto"


def test_event_starting_at_first_reading_and_closed_later() -> None:
    eq = _make_equipment(limite_c=8.0)
    readings = _make_readings([9.0, 8.5, 7.0], start_time="2026-12-15 00:00:00")

    events = detect_equipment_events(eq, readings)

    assert len(events) == 1
    assert events[0].inicio == "2026-12-15 00:00:00"
    assert events[0].fin == "2026-12-15 00:10:00"
    assert events[0].duracion_minutos == pytest.approx(10.0, abs=1e-6)
    assert events[0].estado == "cerrado"


def test_independent_equipment_events_and_chronological_sorting() -> None:
    eq_a = _make_equipment(
        equipo_id="EQ_A",
        local="Local Norte",
        nombre="Camara de congelados",
        tipo="congelado",
        limite_c=-15.0,
    )
    eq_b = _make_equipment(
        equipo_id="EQ_B",
        local="Local Sur",
        nombre="Camara de congelados",
        tipo="refrigerado",
        limite_c=8.0,
    )
    readings_a = _make_readings(
        [-18.0, -14.0, -13.0, -16.0],
        equipo_id="EQ_A",
        start_time="2026-12-15 12:00:00",
    )
    readings_b = _make_readings(
        [4.0, 9.0, 6.0, 10.0],
        equipo_id="EQ_B",
        start_time="2026-12-15 09:00:00",
    )

    events = detect_all_events(
        [eq_a, eq_b],
        {"EQ_A": readings_a, "EQ_B": readings_b},
    )

    assert len(events) == 3
    # Sorted by inicio ascending: EQ_B (09:05), EQ_B (09:15 open), EQ_A (12:05)
    assert [e.equipo_id for e in events] == ["EQ_B", "EQ_B", "EQ_A"]
    assert events[0].local == "Local Sur"
    assert events[0].duracion_minutos == pytest.approx(5.0, abs=1e-6)
    assert events[0].estado == "cerrado"

    assert events[1].fin is None
    assert events[1].duracion_minutos is None
    assert events[1].estado == "abierto"

    assert events[2].local == "Local Norte"
    assert events[2].duracion_minutos == pytest.approx(10.0, abs=1e-6)
    assert events[2].estado == "cerrado"


def test_statistics_calculation_without_intermediate_rounding() -> None:
    eq = _make_equipment(limite_c=8.0)
    # Average = (1.111 + 2.222 + 3.334) / 3 = 2.2223333333333333
    readings = _make_readings([1.111, 2.222, 3.334])

    summary = compute_equipment_summary(eq, readings)

    assert summary.ultima_temperatura_c == pytest.approx(3.334, abs=1e-9)
    assert summary.minima_c == pytest.approx(1.111, abs=1e-9)
    assert summary.maxima_c == pytest.approx(3.334, abs=1e-9)
    assert summary.promedio_c == pytest.approx(6.667 / 3.0, abs=1e-9)
    assert summary.cantidad_lecturas == 3
    assert summary.tiene_eventos is False
    assert summary.cantidad_eventos == 0


def test_summary_flags_open_event_as_having_events() -> None:
    eq = _make_equipment(limite_c=8.0)
    readings = _make_readings([4.0, 9.2])

    summary = compute_equipment_summary(eq, readings)

    assert summary.tiene_eventos is True
    assert summary.cantidad_eventos == 1
    assert summary.cantidad_lecturas == 2


def test_non_chronological_readings_raise_value_error() -> None:
    eq = _make_equipment(limite_c=8.0)
    readings = _make_readings([4.0, 5.0])
    out_of_order = [readings[1], readings[0]]

    with pytest.raises(ValueError, match="strictly chronological"):
        detect_equipment_events(eq, out_of_order)

    with pytest.raises(ValueError, match="strictly chronological"):
        compute_equipment_summary(eq, out_of_order)


def test_empty_readings_raise_value_error_in_summary() -> None:
    eq = _make_equipment(limite_c=8.0)

    with pytest.raises(ValueError, match="no readings"):
        compute_equipment_summary(eq, [])

