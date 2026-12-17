"""Level B integration tests: real CSV files and FastAPI endpoints."""

from __future__ import annotations

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.loader import load_dataset
from app.main import create_app

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


@pytest.fixture(scope="module")
def client() -> TestClient:
    app = create_app(data_dir=DATA_DIR, validate_production=True)
    return TestClient(app)


def test_real_csv_dataset_integrity() -> None:
    dataset = load_dataset(
        DATA_DIR / "equipos.csv",
        DATA_DIR / "lecturas.csv",
        validate_production=True,
    )

    assert len(dataset.equipos) == 6
    total_readings = sum(len(rows) for rows in dataset.readings_by_equipment.values())
    assert total_readings == 1728

    for equipment in dataset.equipos:
        rows = dataset.readings_by_equipment[equipment.equipo_id]
        assert len(rows) == 288
        assert rows[0].fecha_hora == "2026-12-15 00:00:00"
        assert rows[-1].fecha_hora == "2026-12-15 23:55:00"


def test_get_equipos_returns_verified_statistics_and_event_flags(client: TestClient) -> None:
    response = client.get("/api/equipos")

    assert response.status_code == 200
    payload = response.json()
    assert len(payload) == 6

    by_id = {item["equipo_id"]: item for item in payload}

    # Verify expected equipment with events
    flagged = {item["equipo_id"] for item in payload if item["tiene_eventos"]}
    assert flagged == {"EQ_01", "EQ_03", "EQ_05"}

    # Spot-check verified statistics for every equipment with explicit numeric tolerances
    expected_stats = {
        "EQ_01": (-19.46, -21.18, -12.22, -19.689861111111124, 1),
        "EQ_02": (4.76, 2.82, 5.16, 4.009826388888889, 0),
        "EQ_03": (4.14, 2.84, 9.78, 4.082013888888889, 1),
        "EQ_04": (-19.79, -21.14, -16.85, -19.9403125, 0),
        "EQ_05": (4.66, 2.83, 10.57, 4.24, 1),
        "EQ_06": (-19.49, -21.16, -16.84, -19.97902777777778, 0),
    }

    for eq_id, (latest, minimum, maximum, average, event_count) in expected_stats.items():
        item = by_id[eq_id]
        assert item["cantidad_lecturas"] == 288
        assert item["ultima_temperatura_c"] == pytest.approx(latest, abs=1e-6)
        assert item["minima_c"] == pytest.approx(minimum, abs=1e-6)
        assert item["maxima_c"] == pytest.approx(maximum, abs=1e-6)
        assert item["promedio_c"] == pytest.approx(average, abs=1e-6)
        assert item["cantidad_eventos"] == event_count
        assert item["tiene_eventos"] is (event_count > 0)


def test_get_equipo_lecturas_returns_full_day_series(client: TestClient) -> None:
    response = client.get("/api/equipos/EQ_01/lecturas")

    assert response.status_code == 200
    payload = response.json()
    assert payload["equipo"] == {
        "equipo_id": "EQ_01",
        "local": "Local Norte",
        "nombre": "Camara de congelados",
        "tipo": "congelado",
        "limite_c": -15.0,
    }
    lecturas = payload["lecturas"]
    assert len(lecturas) == 288
    assert lecturas[0]["fecha_hora"] == "2026-12-15 00:00:00"
    assert lecturas[0]["temperatura_c"] == pytest.approx(-19.94, abs=1e-6)
    assert lecturas[-1]["fecha_hora"] == "2026-12-15 23:55:00"
    assert lecturas[-1]["temperatura_c"] == pytest.approx(-19.46, abs=1e-6)


def test_get_equipo_lecturas_unknown_id_returns_404(client: TestClient) -> None:
    response = client.get("/api/equipos/EQ_999/lecturas")

    assert response.status_code == 404
    assert "EQ_999" in response.json()["detail"]


def test_get_eventos_returns_three_chronological_closed_events(client: TestClient) -> None:
    response = client.get("/api/eventos")

    assert response.status_code == 200
    events = response.json()
    assert len(events) == 3

    expected = [
        {
            "equipo_id": "EQ_03",
            "local": "Local Centro",
            "nombre": "Camara de carnes",
            "limite_c": 8.0,
            "inicio": "2026-12-15 09:30:00",
            "fin": "2026-12-15 09:50:00",
            "duracion_minutos": 20.0,
            "estado": "cerrado",
        },
        {
            "equipo_id": "EQ_01",
            "local": "Local Norte",
            "nombre": "Camara de congelados",
            "limite_c": -15.0,
            "inicio": "2026-12-15 13:10:00",
            "fin": "2026-12-15 13:55:00",
            "duracion_minutos": 45.0,
            "estado": "cerrado",
        },
        {
            "equipo_id": "EQ_05",
            "local": "Local Sur",
            "nombre": "Vitrina de fiambres",
            "limite_c": 8.0,
            "inicio": "2026-12-15 18:00:00",
            "fin": "2026-12-15 19:05:00",
            "duracion_minutos": 65.0,
            "estado": "cerrado",
        },
    ]

    for actual, exp in zip(events, expected, strict=True):
        assert actual["equipo_id"] == exp["equipo_id"]
        assert actual["local"] == exp["local"]
        assert actual["nombre"] == exp["nombre"]
        assert actual["limite_c"] == pytest.approx(exp["limite_c"], abs=1e-6)
        assert actual["inicio"] == exp["inicio"]
        assert actual["fin"] == exp["fin"]
        assert actual["duracion_minutos"] == pytest.approx(exp["duracion_minutos"], abs=1e-6)
        assert actual["estado"] == exp["estado"]

