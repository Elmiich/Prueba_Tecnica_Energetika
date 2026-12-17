"""Pure business logic for temperature statistics and out-of-limit event detection."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from .models import Equipment, EquipmentSummary, OutOfLimitEvent, Reading


def _ensure_chronological(readings: Sequence[Reading], equipo_id: str) -> None:
    for idx in range(1, len(readings)):
        if readings[idx].timestamp <= readings[idx - 1].timestamp:
            raise ValueError(
                f"Readings for '{equipo_id}' must be strictly chronological "
                f"('{readings[idx].fecha_hora}' follows '{readings[idx - 1].fecha_hora}')."
            )


def detect_equipment_events(
    equipment: Equipment,
    readings: Sequence[Reading],
) -> list[OutOfLimitEvent]:
    """Detect out-of-limit temperature events for a single equipment unit.

    Business rules:
    - Out of limit strictly when temperatura_c > limite_c.
    - Event starts at the first reading above limite_c.
    - Event ends at the first subsequent reading <= limite_c.
    - Duration is (end - start) in minutes.
    - An event without a return reading remains open (fin=None, duracion_minutos=None, estado="abierto").
    """
    _ensure_chronological(readings, equipment.equipo_id)

    events: list[OutOfLimitEvent] = []
    open_start: Reading | None = None

    for reading in readings:
        is_above_limit = reading.temperatura_c > equipment.limite_c

        if is_above_limit:
            if open_start is None:
                open_start = reading
        elif open_start is not None:
            duration_minutes = (
                reading.timestamp - open_start.timestamp
            ).total_seconds() / 60.0
            events.append(
                OutOfLimitEvent(
                    equipo_id=equipment.equipo_id,
                    local=equipment.local,
                    nombre=equipment.nombre,
                    limite_c=equipment.limite_c,
                    inicio=open_start.fecha_hora,
                    fin=reading.fecha_hora,
                    duracion_minutos=duration_minutes,
                    estado="cerrado",
                )
            )
            open_start = None

    if open_start is not None:
        events.append(
            OutOfLimitEvent(
                equipo_id=equipment.equipo_id,
                local=equipment.local,
                nombre=equipment.nombre,
                limite_c=equipment.limite_c,
                inicio=open_start.fecha_hora,
                fin=None,
                duracion_minutos=None,
                estado="abierto",
            )
        )

    return events


def detect_all_events(
    equipos: Sequence[Equipment],
    readings_by_equipment: Mapping[str, Sequence[Reading]],
) -> list[OutOfLimitEvent]:
    """Detect events independently per equipment and return them sorted chronologically."""
    all_events: list[OutOfLimitEvent] = []
    for equipment in equipos:
        readings = readings_by_equipment.get(equipment.equipo_id, ())
        all_events.extend(detect_equipment_events(equipment, readings))

    all_events.sort(key=lambda event: (event.inicio, event.equipo_id))
    return all_events


def compute_equipment_summary(
    equipment: Equipment,
    readings: Sequence[Reading],
    events: Sequence[OutOfLimitEvent] | None = None,
) -> EquipmentSummary:
    """Compute daily statistics for one equipment using original unrounded values."""
    if not readings:
        raise ValueError(f"Cannot compute statistics for '{equipment.equipo_id}' with no readings.")

    _ensure_chronological(readings, equipment.equipo_id)

    temperatures = [reading.temperatura_c for reading in readings]
    equipment_events = (
        list(events) if events is not None else detect_equipment_events(equipment, readings)
    )

    return EquipmentSummary(
        equipo_id=equipment.equipo_id,
        local=equipment.local,
        nombre=equipment.nombre,
        tipo=equipment.tipo,
        limite_c=equipment.limite_c,
        ultima_temperatura_c=temperatures[-1],
        minima_c=min(temperatures),
        maxima_c=max(temperatures),
        promedio_c=sum(temperatures) / len(temperatures),
        cantidad_lecturas=len(temperatures),
        tiene_eventos=len(equipment_events) > 0,
        cantidad_eventos=len(equipment_events),
    )

