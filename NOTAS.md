# Notas de la prueba técnica

## 1. ¿Qué le corregiste o rechazaste a la IA, y por qué?

- **Versión de Python:** Se ajustó el requisito de `Python 3.12+` a `Python 3.11+` para trabajar directamente con el entorno `3.11.4` ya instalado. Se corrigio esta confusión generada por tener 2 intérpretes en el equipo (Versión de Microsoft Store y versión instalada manualmente)
- **Modelo de evento abierto:** Se amplió el contrato de `/api/eventos` para incluir explícitamente `estado: "abierto" | "cerrado"` junto con `fin: null` y `duracion_minutos: null`, en lugar de depender solo de inferirlo por valores nulos, reforzando que nunca se invente una hora de cierre.
- **Estrategia de testing en dos niveles:** Se exigió separar tests unitarios con datos pequeños y controlados (usando tolerancias numéricas explícitas) de los tests de integración con los CSV originales, para no validar la lógica de negocio únicamente contra el dataset real.
- **Identificación de equipos y precisión:** Se reafirmó mostrar siempre `local`, `nombre` y `equipo_id` por la colisión de nombres (`Camara de congelados` en `EQ_01` y `EQ_06`) y mantener todos los cálculos sin redondeo intermedio en el backend, delegando el redondeo exclusivamente a la UI.

## 2. ¿Cómo comprobaste que los eventos fuera de límite están bien calculados?

- **Inspección directa de los CSV originales:** Se revisaron las lecturas exactas antes, durante y después de cada cruce de umbral en `data/lecturas.csv` contra los límites de `data/equipos.csv`, confirmando 3 eventos cerrados: `EQ_03` (`09:30`–`09:50`, 20 min), `EQ_01` (`13:10`–`13:55`, 45 min) y `EQ_05` (`18:00`–`19:05`, 65 min).
- **Tests unitarios controlados (`backend/tests/test_analytics.py`):** 12 casos que validan igualdad exacta al límite (`==` no dispara evento), superación estricta (`>` en positivos y negativos), eventos de 1 lectura, lecturas consecutivas, múltiples eventos separados, eventos abiertos sin retorno, independencia entre equipos y cálculos sin redondeo previo.
- **Tests de integración (`backend/tests/test_integration.py`) y prueba HTTP en vivo:** 5 tests contra los CSV reales mediante `TestClient` y verificación directa de los 3 endpoints sobre el servidor `uvicorn` levantado.

## 3. Si tuvieras una hora más, ¿qué harías?

- **Mejora de accesibilidad:** Agregar controles y mejoras para el gráfico, como por ejemplo la opcion de zoom para expandir una franja horaria y ver las lecturas a mayor detalle o directamente seleccionar una franja horaria para ver los eventos.
- **Mejoras operativas en el dashboard:** Añadir filtros por local y tipo de equipo, exportación de eventos a CSV, vista de maquinas simultaneas.

