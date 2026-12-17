"""Domain models and API response schemas."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Literal

from pydantic import BaseModel

EventStatus = Literal["cerrado", "abierto"]


@dataclass(frozen=True)
class Equipment:
    """Refrigeration equipment metadata loaded from equipos.csv."""

    equipo_id: str
    local: str
    nombre: str
    tipo: str
    limite_c: float


@dataclass(frozen=True)
class Reading:
    """Single temperature reading loaded from lecturas.csv."""

    fecha_hora: str
    timestamp: datetime
    equipo_id: str
    temperatura_c: float


@dataclass(frozen=True)
class Dataset:
    """Validated in-memory dataset of equipment and grouped readings."""

    equipos: list[Equipment]
    equipos_by_id: dict[str, Equipment]
    readings_by_equipment: dict[str, list[Reading]]


class EquipmentInfo(BaseModel):
    """Equipment metadata returned alongside time-series readings."""

    equipo_id: str
    local: str
    nombre: str
    tipo: str
    limite_c: float


class EquipmentSummary(BaseModel):
    """Equipment metadata with daily statistics and event flags."""

    equipo_id: str
    local: str
    nombre: str
    tipo: str
    limite_c: float
    ultima_temperatura_c: float
    minima_c: float
    maxima_c: float
    promedio_c: float
    cantidad_lecturas: int
    tiene_eventos: bool
    cantidad_eventos: int


class ReadingItem(BaseModel):
    """Single reading serialized for the time-series endpoint."""

    fecha_hora: str
    temperatura_c: float


class EquipmentReadingsResponse(BaseModel):
    """Response payload for GET /api/equipos/{equipo_id}/lecturas."""

    equipo: EquipmentInfo
    lecturas: list[ReadingItem]


class OutOfLimitEvent(BaseModel):
    """Out-of-limit temperature event."""

    equipo_id: str
    local: str
    nombre: str
    limite_c: float
    inicio: str
    fin: str | None
    duracion_minutos: float | None
    estado: EventStatus

