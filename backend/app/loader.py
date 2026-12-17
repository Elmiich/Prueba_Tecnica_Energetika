"""CSV loading and validation for equipment and temperature readings."""

from __future__ import annotations

import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path

from .models import Dataset, Equipment, Reading

TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"
REQUIRED_EQUIPMENT_COLUMNS = ("equipo_id", "local", "nombre", "tipo", "limite_c")
REQUIRED_READING_COLUMNS = ("fecha_hora", "equipo_id", "temperatura_c")


class DataValidationError(ValueError):
    """Raised when CSV source files fail structural or integrity validation."""


def _validate_columns(
    actual_columns: list[str] | None,
    required_columns: tuple[str, ...],
    file_path: Path,
) -> None:
    if not actual_columns:
        raise DataValidationError(f"CSV file '{file_path}' is missing a header row.")
    missing = [col for col in required_columns if col not in actual_columns]
    if missing:
        raise DataValidationError(
            f"CSV file '{file_path}' is missing required columns: {missing}."
        )


def load_equipos(path: Path) -> list[Equipment]:
    """Load and validate equipment metadata from equipos.csv."""
    if not path.is_file():
        raise DataValidationError(f"Equipment CSV file not found: '{path}'.")

    equipos: list[Equipment] = []
    seen_ids: set[str] = set()

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        _validate_columns(reader.fieldnames, REQUIRED_EQUIPMENT_COLUMNS, path)

        for row_num, row in enumerate(reader, start=2):
            equipo_id = (row["equipo_id"] or "").strip()
            local = (row["local"] or "").strip()
            nombre = (row["nombre"] or "").strip()
            tipo = (row["tipo"] or "").strip()

            if not all((equipo_id, local, nombre, tipo)):
                raise DataValidationError(
                    f"Empty required field in '{path}' at row {row_num}."
                )
            if equipo_id in seen_ids:
                raise DataValidationError(
                    f"Duplicate equipo_id '{equipo_id}' in '{path}' at row {row_num}."
                )

            try:
                limite_c = float(row["limite_c"])
            except (TypeError, ValueError) as exc:
                raise DataValidationError(
                    f"Invalid limite_c '{row['limite_c']}' in '{path}' at row {row_num}."
                ) from exc

            seen_ids.add(equipo_id)
            equipos.append(
                Equipment(
                    equipo_id=equipo_id,
                    local=local,
                    nombre=nombre,
                    tipo=tipo,
                    limite_c=limite_c,
                )
            )

    if not equipos:
        raise DataValidationError(f"Equipment CSV file '{path}' contains no rows.")

    return equipos


def load_lecturas(
    path: Path,
    valid_equipment_ids: set[str],
) -> dict[str, list[Reading]]:
    """Load and validate temperature readings from lecturas.csv."""
    if not path.is_file():
        raise DataValidationError(f"Readings CSV file not found: '{path}'.")

    grouped: dict[str, list[Reading]] = defaultdict(list)

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        _validate_columns(reader.fieldnames, REQUIRED_READING_COLUMNS, path)

        for row_num, row in enumerate(reader, start=2):
            fecha_hora = (row["fecha_hora"] or "").strip()
            equipo_id = (row["equipo_id"] or "").strip()

            if equipo_id not in valid_equipment_ids:
                raise DataValidationError(
                    f"Unknown equipo_id '{equipo_id}' in '{path}' at row {row_num}."
                )

            try:
                timestamp = datetime.strptime(fecha_hora, TIMESTAMP_FORMAT)
            except ValueError as exc:
                raise DataValidationError(
                    f"Invalid fecha_hora '{fecha_hora}' in '{path}' at row {row_num}."
                ) from exc

            try:
                temperatura_c = float(row["temperatura_c"])
            except (TypeError, ValueError) as exc:
                raise DataValidationError(
                    f"Invalid temperatura_c '{row['temperatura_c']}' in '{path}' at row {row_num}."
                ) from exc

            equipment_readings = grouped[equipo_id]
            if equipment_readings and timestamp <= equipment_readings[-1].timestamp:
                raise DataValidationError(
                    f"Readings for '{equipo_id}' are not strictly chronological at row {row_num} "
                    f"('{fecha_hora}' after '{equipment_readings[-1].fecha_hora}')."
                )

            equipment_readings.append(
                Reading(
                    fecha_hora=fecha_hora,
                    timestamp=timestamp,
                    equipo_id=equipo_id,
                    temperatura_c=temperatura_c,
                )
            )

    return {eq_id: grouped.get(eq_id, []) for eq_id in valid_equipment_ids}


def validate_production_dataset(
    dataset: Dataset,
    *,
    expected_equipment_count: int = 6,
    expected_readings_per_equipment: int = 288,
    expected_date: str = "2026-12-15",
) -> None:
    """Validate expected invariants of the production assessment CSV dataset."""
    if len(dataset.equipos) != expected_equipment_count:
        raise DataValidationError(
            f"Expected {expected_equipment_count} equipment units, found {len(dataset.equipos)}."
        )

    for equipment in dataset.equipos:
        readings = dataset.readings_by_equipment.get(equipment.equipo_id, [])
        if len(readings) != expected_readings_per_equipment:
            raise DataValidationError(
                f"Expected {expected_readings_per_equipment} readings for '{equipment.equipo_id}', "
                f"found {len(readings)}."
            )
        for reading in readings:
            reading_date = reading.timestamp.date().isoformat()
            if reading_date != expected_date:
                raise DataValidationError(
                    f"Expected date '{expected_date}' for '{equipment.equipo_id}', "
                    f"found '{reading_date}' at '{reading.fecha_hora}'."
                )


def load_dataset(
    equipos_path: Path,
    lecturas_path: Path,
    *,
    validate_production: bool = True,
) -> Dataset:
    """Load, associate, and validate both source CSV files."""
    equipos = load_equipos(equipos_path)
    equipos_by_id = {eq.equipo_id: eq for eq in equipos}
    readings_by_equipment = load_lecturas(lecturas_path, set(equipos_by_id.keys()))

    dataset = Dataset(
        equipos=equipos,
        equipos_by_id=equipos_by_id,
        readings_by_equipment=readings_by_equipment,
    )

    if validate_production:
        validate_production_dataset(dataset)

    return dataset

