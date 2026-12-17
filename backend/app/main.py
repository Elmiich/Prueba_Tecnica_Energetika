"""FastAPI REST API for supermarket refrigeration temperature monitoring."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .analytics import compute_equipment_summary, detect_all_events, detect_equipment_events
from .loader import load_dataset
from .models import (
    EquipmentInfo,
    EquipmentReadingsResponse,
    EquipmentSummary,
    OutOfLimitEvent,
    ReadingItem,
)

DEFAULT_DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def create_app(
    data_dir: Path | None = None,
    *,
    validate_production: bool = True,
) -> FastAPI:
    """Create and configure the FastAPI application backed by validated CSV files."""
    resolved_dir = data_dir or DEFAULT_DATA_DIR
    dataset = load_dataset(
        resolved_dir / "equipos.csv",
        resolved_dir / "lecturas.csv",
        validate_production=validate_production,
    )

    events_by_equipment = {
        equipment.equipo_id: detect_equipment_events(
            equipment,
            dataset.readings_by_equipment[equipment.equipo_id],
        )
        for equipment in dataset.equipos
    }
    summaries: list[EquipmentSummary] = [
        compute_equipment_summary(
            equipment,
            dataset.readings_by_equipment[equipment.equipo_id],
            events=events_by_equipment[equipment.equipo_id],
        )
        for equipment in dataset.equipos
    ]
    all_events: list[OutOfLimitEvent] = detect_all_events(
        dataset.equipos,
        dataset.readings_by_equipment,
    )

    application = FastAPI(
        title="Temperature Monitoring API",
        version="1.0.0",
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:5173",
            "http://127.0.0.1:5173",
        ],
        allow_methods=["GET"],
        allow_headers=["*"],
    )

    @application.get("/api/equipos", response_model=list[EquipmentSummary])
    def list_equipos() -> list[EquipmentSummary]:
        return summaries

    @application.get(
        "/api/equipos/{equipo_id}/lecturas",
        response_model=EquipmentReadingsResponse,
    )
    def get_equipo_lecturas(equipo_id: str) -> EquipmentReadingsResponse:
        equipment = dataset.equipos_by_id.get(equipo_id)
        if equipment is None:
            raise HTTPException(
                status_code=404,
                detail=f"Equipment '{equipo_id}' not found",
            )

        readings = dataset.readings_by_equipment[equipo_id]
        return EquipmentReadingsResponse(
            equipo=EquipmentInfo(
                equipo_id=equipment.equipo_id,
                local=equipment.local,
                nombre=equipment.nombre,
                tipo=equipment.tipo,
                limite_c=equipment.limite_c,
            ),
            lecturas=[
                ReadingItem(
                    fecha_hora=reading.fecha_hora,
                    temperatura_c=reading.temperatura_c,
                )
                for reading in readings
            ],
        )

    @application.get("/api/eventos", response_model=list[OutOfLimitEvent])
    def list_eventos() -> list[OutOfLimitEvent]:
        return all_events

    return application


app = create_app()

