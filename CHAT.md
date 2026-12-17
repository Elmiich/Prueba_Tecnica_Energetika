Actúa como un Tech Lead y Senior Full Stack Developer
para el proyecto Prueba_Tecnica_Energetika.

Antes de comenzar, lee y comprende:

1. AGENTS.md
2. Enunciado.md
3. data/equipos.csv
4. data/lecturas.csv

Quiero trabajar de forma incremental y validar cada decisión.

PRIMERA FASE: INSPECCIÓN Y ANÁLISIS.

Todavía NO escribas código ni modifiques archivos.

Realiza lo siguiente:

1. Analiza la estructura de ambos CSV.
2. Identifica sus columnas y tipos de datos.
3. Comprueba la cantidad de equipos.
4. Comprueba la cantidad de lecturas por equipo.
5. Comprueba el rango de fechas y horas.
6. Identifica los límites de temperatura.
7. Comprueba que las lecturas estén ordenadas.
8. Verifica que los datos coincidan con el enunciado.
9. Identifica ambigüedades en las reglas de negocio.

Después presenta:

A. Resumen de los datos.
B. Validaciones realizadas y resultados.
C. Riesgos o inconsistencias detectadas.
D. Arquitectura mínima recomendada usando
   Python, FastAPI, Svelte, TypeScript y Chart.js.
E. Plan de implementación priorizado para los 60 minutos.

IMPORTANTE:

- No inventes resultados.
- No modifiques los CSV originales.
- No instales dependencias.
- No generes código.
- Si algo no puede verificarse, indícalo.
- Espera mi aprobación antes de continuar.

Quiero que cuestiones supuestos y justifiques
tus recomendaciones técnicas.




A continuación presento el resultado de la Fase 1: Inspección y Análisis basada en la lectura directa de AGENTS.md, Enunciado.md, equipos.csv y lecturas.csv. No se modificó ningún archivo ni se instalaron dependencias.

A. Resumen de los datos
1. equipos.csv

  
Filas: 6 registros (7 líneas incluyendo encabezado), codificación UTF-8 sin BOM, saltos de línea CRLF.

  
Columnas y tipos inferidos:
  
  

  
equipo_id (str, clave primaria): EQ_01 a EQ_06

  
local (str): 3 locales (Local Norte, Local Centro, Local Sur), 2 equipos por local

  
nombre (str): nombre descriptivo del equipo

  
tipo (str enum): congelado (3) o refrigerado (3)

  
limite_c (float, punto decimal): -15.0 para congelados, 8.0 para refrigerados

  

  
equipo_id	local	nombre	tipo	limite_c (°C)
EQ_01	Local Norte	Camara de congelados	congelado	-15.0
EQ_02	Local Norte	Vitrina de lacteos	refrigerado	8.0
EQ_03	Local Centro	Camara de carnes	refrigerado	8.0
EQ_04	Local Centro	Isla de helados	congelado	-15.0
EQ_05	Local Sur	Vitrina de fiambres	refrigerado	8.0
EQ_06	Local Sur	Camara de congelados	congelado	-15.0
2. lecturas.csv

  
Filas: 1.728 registros (1.729 líneas incluyendo encabezado), codificación UTF-8 sin BOM, CRLF.

  
Columnas y tipos inferidos:
  
  

  
fecha_hora (datetime naive, formato YYYY-MM-DD HH:MM:SS, sin zona horaria)

  
equipo_id (str, clave foránea hacia equipos.csv)

  
temperatura_c (float, punto decimal, 2 decimales en origen)

  

  
3. Estadísticas y eventos verificados sobre el dataset real

Aplicando la regla estricta (temperatura_c > limite_c, inicio = primera lectura sobre límite, fin = primera lectura posterior <= limite_c):

Equipo	Última (°C)	Mín (°C)	Máx (°C)	Promedio exacto (°C)	Eventos	Detalle de evento
EQ_01	-19.46	-21.18	-12.22	-19.689861	1	13:10:00 → 13:55:00 (45 min, 9 lecturas > -15.0)
EQ_02	4.76	2.82	5.16	4.009826	0	—
EQ_03	4.14	2.84	9.78	4.082014	1	09:30:00 → 09:50:00 (20 min, 4 lecturas > 8.0)
EQ_04	-19.79	-21.14	-16.85	-19.940312	0	—
EQ_05	4.66	2.83	10.57	4.240000	1	18:00:00 → 19:05:00 (65 min, 13 lecturas > 8.0)
EQ_06	-19.49	-21.16	-16.84	-19.979028	0	—

(Nota: los 3 equipos que deben marcarse en rojo en la tabla son EQ_01, EQ_03 y EQ_05.)

B. Validaciones realizadas y resultados
Validación	Resultado	Detalle
Columnas exactas en ambos CSV	OK	Coinciden 100% con Enunciado.md y AGENTS.md
Cantidad de equipos	OK	Exactamente 6 equipos en 3 locales
Lecturas por equipo	OK	Exactamente 288 lecturas por cada uno de los 6 equipos (1.728 total)
Integridad referencial (equipo_id)	OK	0 IDs huérfanos o desconocidos
Filas malformadas / nulos / decimales	OK	0 errores de parseo; todos los decimales usan .
Rango de fecha y hora	OK	Fecha única 2026-12-15, desde 00:00:00 hasta 23:55:00
Intervalo entre lecturas por equipo	OK	Delta constante de 0:05:00 sin saltos ni duplicados (dups = 0)
Orden cronológico	OK	Globalmente no decreciente; estrictamente creciente por equipo
Casos borde en datos reales	Verificado	0 lecturas exactamente iguales al límite; 0 eventos abiertos al final del día
Estado de carpetas del proyecto	Verificado	backend/ y frontend/ existen y están actualmente vacías
Entorno local instalado	Atención	Python 3.11.4 (C:\Python311\python.exe), Node v23.10.0, npm 11.4.0
C. Riesgos, inconsistencias y ambigüedades detectadas
1. Inconsistencia de entorno (Python 3.11.4 vs 3.12+)

  
AGENTS.md indica Python 3.12+, pero en la máquina solo está instalado Python 3.11.4.

  
Recomendación: Trabajar con Python 3.11.4 (evitando sintaxis exclusiva de 3.12 como type Alias = ...). Instalar 3.12 consumiría tiempo valioso de los 60 minutos sin aportar beneficio funcional a FastAPI ni Pytest.

  
2. Nombres de equipo duplicados entre locales

  
EQ_01 (Local Norte) y EQ_06 (Local Sur) comparten exactamente el mismo nombre: "Camara de congelados".

  
Riesgo: Si en la tabla de eventos o en el selector del gráfico se muestra solo nombre, el usuario no podrá distinguir ambos equipos.

  
Recomendación: Identificar siempre cada equipo combinando local + nombre (y/o equipo_id), ej. Local Norte — Camara de congelados (EQ_01).

  
3. Ambigüedades en las reglas de negocio (a confirmar antes de codificar)

  
Evento abierto al final del día (sin lectura de retorno):
  
  

  
El enunciado define fin como "la primera lectura que vuelve a estar igual o bajo el límite", pero no dice qué hacer si el día termina sobre el límite. AGENTS.md prohíbe inventar una hora de fin.

  
Propuesta: Devolver fin: null y duracion_minutos: null en la API (marcarlo como "En curso" en UI) y cubrirlo con tests unitarios.

  

  
Precisión numérica API vs UI:
  
  

  
AGENTS.md prohíbe redondear antes de calcular promedios, pero no define el redondeo de presentación.

  
Propuesta: La API devuelve los valores float exactos (sin redondeo destructivo) y el frontend formatea a 2 decimales para mostrar en pantalla.

  

  
Orden de la lista de eventos:
  
  

  
No está especificado si ordenar por hora de inicio o por equipo.

  
Propuesta: Ordenar cronológicamente por inicio ascendente (desempate por equipo_id), ya que facilita reconstruir la línea temporal de incidentes del día.

  

  
Manejo de timestamps sin zona horaria (naive) en frontend:
  
  

  
Riesgo clásico: Usar new Date("2026-12-15 13:10:00") en JavaScript interpreta la fecha según la zona horaria del navegador y puede desplazar las horas.

  
Propuesta: Tratar fecha_hora como string naive ISO/texto ("2026-12-15 13:10:00") y extraer "HH:MM" por slicing de string en UI, sin conversiones de timezone.

  

  
Validaciones de dataset de producción vs reutilización en tests:
  
  

  
AGENTS.md exige verificar 6 equipos, 288 lecturas/equipo y fecha 2026-12-15.

  
Cuestionamiento: Si acoplamos esas aserciones fijas al motor de cálculo/carga, complicaremos los tests unitarios con fixtures pequeños.

  
Propuesta: Mantener la lógica de cálculo (stats, events) pura e independiente de esas constantes, y aplicar la validación estricta del dataset en una función dedicada de validación de carga (validate_dataset) que se ejecuta al iniciar el backend.

  

  
D. Arquitectura mínima recomendada

Manteniendo estrictamente el stack acordado y sin introducir frameworks innecesarios ni base de datos (los CSV son estáticos y de solo 1.728 filas):

text
Prueba_Tecnica_Energetika/
├── data/                         # Intactos: equipos.csv, lecturas.csv
├── backend/
│   ├── app/
│   │   ├── main.py               # App FastAPI, CORS, carga inicial en memoria y rutas
│   │   ├── models.py             # Schemas Pydantic (EquipmentSummary, Reading, OutOfLimitEvent)
│   │   ├── loader.py             # Lectura CSV + validación estructural y de integridad
│   │   └── analytics.py          # Funciones puras: estadísticas y detección de eventos
│   ├── tests/
│   │   ├── test_analytics.py     # Casos borde (igual al límite, 1 lectura, abiertos, múltiples, etc.)
│   │   └── test_api.py           # Integración con TestClient sobre dataset real
│   └── requirements.txt          # fastapi, uvicorn, pytest, httpx
├── frontend/                     # Vite + Svelte + TypeScript + Chart.js
│   ├── vite.config.ts            # Proxy /api -> http://127.0.0.1:8000 (evita problemas CORS)
│   └── src/
│       ├── lib/
│       │   ├── api.ts            # Cliente tipado para /api/equipos, /lecturas y /eventos
│       │   └── types.ts          # Interfaces TypeScript espejo de los contratos API
│       ├── components/
│       │   ├── EquipmentTable.svelte     # Tabla con resaltado en rojo y selección de fila
│       │   ├── TemperatureChart.svelte   # Gráfico Chart.js 00:00–23:55 + línea de límite
│       │   └── EventsList.svelte         # Lista de eventos fuera de límite
│       └── App.svelte            # Orquestación, estados loading/error y equipo seleccionado
├── README.md                     # <= 5 líneas
└── NOTAS.md                      # 3 respuestas breves
Contratos REST propuestos

  
GET /api/equipos → lista de equipos con { equipo_id, local, nombre, tipo, limite_c, ultima_temperatura_c, minima_c, maxima_c, promedio_c, tiene_eventos, cantidad_eventos }.

  
GET /api/equipos/{equipo_id}/lecturas → { equipo: {...}, lecturas: [{ fecha_hora, temperatura_c }] } (404 si equipo_id no existe).

  
GET /api/eventos → lista de { equipo_id, local, nombre, limite_c, inicio, fin, duracion_minutos }.

  

Justificación sobre Chart.js: Para dibujar la línea horizontal del límite no es necesario instalar chartjs-plugin-annotation (evitamos una dependencia extra); se puede renderizar como un segundo dataset constante ([limite_c, ..., limite_c]) con línea punteada roja y sin puntos, lo que es más simple, rápido y 100% compatible con cualquier versión de Chart.js.

E. Plan de implementación priorizado (60 minutos)
Bloque	Duración	Incremento	Criterio de verificación
1. Base Backend + Dominio	12 min	Crear venv, instalar fastapi, uvicorn, pytest, httpx; implementar loader.py y analytics.py.	Lógica pura separada y validada contra los CSV reales.
2. Tests Unitarios de Negocio	10 min	Implementar test_analytics.py cubriendo los 10 escenarios de AGENTS.md.	pytest pasa 100% en casos borde y en los números reales del CSV.
3. API REST + Tests API	8 min	Implementar models.py, main.py (3 endpoints) y test_api.py.	pytest completo verde + verificación rápida de endpoints.
4. Setup Frontend + Tabla y Eventos	12 min	Scaffold Vite Svelte+TS, instalar chart.js, implementar api.ts, EquipmentTable.svelte (resaltado rojo + selección) y EventsList.svelte.	Datos reales renderizados desde el backend, sin cálculos en frontend.
5. Gráfico Chart.js	10 min	Implementar TemperatureChart.svelte (00:00–23:55, todas las 288 lecturas, línea horizontal de límite, cambio reactivo al seleccionar equipo).	Cambio fluido entre los 6 equipos y línea de límite exacta.
6. Verificación E2E + Documentación	8 min	Prueba en vivo de backend + frontend, escribir README.md (≤ 5 líneas) y borrador/revisión de NOTAS.md.	App corriendo localmente y tests ejecutados tras el último cambio.

Criterio de corte seguro: Al minuto 42 ya tendríamos backend completo, suite de tests aprobada y tabla + eventos funcionando; el gráfico cierra la funcionalidad completa al minuto 52 con 8 minutos de margen para verificación y entrega.

Decisiones pendientes de tu aprobación antes de avanzar a la Fase 2

  
¿Confirmas usar Python 3.11.4 (el instalado en el equipo) en lugar de instalar 3.12?

  
¿Apruebas las decisiones sobre las ambigüedades propuestas (fin/duracion = null en eventos abiertos, API sin redondeo + UI a 2 decimales, orden cronológico ascendente en eventos, identificación local + nombre + equipo_id)?

  
¿Apruebas la arquitectura y comenzar con el Bloque 1 (setup del backend, loader.py y analytics.py)?







  
Estoy de acuerdo con la arquitectura general y con la separación de responsabilidades.

Primero ajustemos los riesgos, inconsistencias y ambiguedades:

Python: Utilizaremos Python 3.11.4, que ya está instalado.
No instalaremos Python 3.12.
Actualiza tu propuesta de entorno a Python 3.11+.

Evento abierto: Mantén la siguiente representación cuando un evento no tenga lectura de retorno:
- fin: null
- duracion_minutos: null
- estado: abierto
Nunca inventes una hora de finalización.

Precision numerica: Los cálculos deben utilizar los valores originales. No redondees durante las operaciones estadísticas. El redondeo debe realizarse exclusivamente en la presentación. Incluye tolerancias apropiadas en los tests numéricos.

Estrategia de testing:
Quiero dos niveles de pruebas:
A. Tests unitarios con datos pequeños y controlados
para validar todas las reglas de negocio y casos borde.

B. Tests de integración con los CSV originales
para comprobar estadísticas, cantidad de lecturas
y eventos reales detectados.

No utilices exclusivamente los CSV reales para validar
la lógica de negocio.

Identificacion de eqipos: En la interfaz y los eventos utiliza local, nombre y equipo_id para evitar confusiones entre equipos con nombres duplicados.

Arquitectura:
Mantén:
- Python + FastAPI.
- Svelte + TypeScript + Vite.
- Chart.js.
- Pytest.

No introduzcas base de datos ni dependencias innecesarias.

TAREA:

Actualiza la propuesta técnica y presenta:

A. Decisiones finales y justificación.
B. Estructura definitiva de carpetas.
C. Contratos JSON de los tres endpoints.
D. Estrategia concreta de testing.

Todavía no escribas código ni modifiques archivos.

Al terminar, espera mi aprobación para comenzar la implementación.








Propuesta técnica actualizada con todas las decisiones acordadas. No se han creado ni modificado archivos.

A. Decisiones finales y justificación
Área	Decisión final	Justificación
Entorno Python	Python 3.11+ (ejecutando sobre 3.11.4 ya instalado). Sin sintaxis exclusiva de 3.12 (type Alias = ...).	Evita perder tiempo instalando un nuevo intérprete; FastAPI, Pydantic v2 y Pytest funcionan de forma nativa y estable en 3.11.
Evento abierto	Cuando un evento no tiene lectura de retorno (<= limite_c): fin: null, duracion_minutos: null, estado: "abierto". Cuando cierra: estado: "cerrado" y duración exacta en minutos ((fin - inicio) / 60).	Cumple estrictamente la regla de no inventar horas de fin y hace explícito el estado para el frontend sin tener que inferirlo solo de null.
Precisión numérica	Cálculos en backend sobre los float originales sin redondeo intermedio; la API devuelve los valores numéricos exactos; el frontend formatea a 2 decimales solo en presentación.	Evita acumulación de errores en promedios y mantiene la fuente de verdad intacta; en tests se usa pytest.approx con tolerancia explícita (abs=1e-6).
Identificación de equipos	Mostrar siempre local, nombre y equipo_id en tabla, selector de gráfico y lista de eventos (ej. Local Norte — Camara de congelados (EQ_01)).	Resuelve la colisión de nombres entre EQ_01 (Local Norte) y EQ_06 (Local Sur), ambos llamados "Camara de congelados".
Orden de eventos	Orden cronológico ascendente por inicio (desempate por equipo_id).	Permite leer la secuencia temporal real de incidentes del día de forma inmediata.
Timestamps	Strings naive YYYY-MM-DD HH:MM:SS en API (sin inventar timezone). El frontend extrae HH:MM por slicing de texto sin usar new Date().	Evita desfases horarios dependientes de la zona horaria del navegador o del sistema operativo.
Idioma y contratos	Código interno (archivos, clases, funciones, variables) en inglés; rutas REST y claves JSON alineadas al dominio y columnas originales de los CSV (equipo_id, limite_c, fecha_hora, temperatura_c, fin, duracion_minutos, estado).	Respeta AGENTS.md sin introducir traducciones innecesarias que puedan desalinear los campos con los CSV o los requisitos del usuario.
Stack y dependencias	Backend: fastapi, uvicorn, pytest, httpx. Frontend: svelte, typescript, vite, chart.js. Sin BD ni plugins adicionales de Chart.js (la línea límite se grafica como un segundo dataset horizontal).	Mínima superficie de fallo y máxima velocidad dentro de los 60 minutos.
B. Estructura definitiva de carpetas
text
Prueba_Tecnica_Energetika/
├── AGENTS.md
├── Enunciado.md
├── README.md                          # <= 5 líneas: cómo instalar y ejecutar
├── NOTAS.md                           # 3 respuestas breves del enunciado
├── data/                              # Intactos (solo lectura)
│   ├── equipos.csv
│   └── lecturas.csv
├── backend/
│   ├── requirements.txt               # fastapi, uvicorn, pytest, httpx
│   ├── app/
│   │   ├── __init__.py
│   │   ├── models.py                  # Schemas Pydantic y dataclasses de dominio
│   │   ├── loader.py                  # Carga CSV + validación estructural e integridad del dataset
│   │   ├── analytics.py               # Funciones puras: estadísticas y detección de eventos
│   │   └── main.py                    # App FastAPI, carga en memoria, manejo de errores y 3 endpoints
│   └── tests/
│       ├── __init__.py
│       ├── test_analytics.py          # Nivel A: tests unitarios con datos sintéticos controlados
│       └── test_integration.py        # Nivel B: tests de integración con los CSV reales + API TestClient
└── frontend/
    ├── package.json
    ├── tsconfig.json
    ├── vite.config.ts                 # Proxy /api -> http://127.0.0.1:8000
    ├── index.html
    └── src/
        ├── main.ts
        ├── App.svelte                 # Estado global (loading, error, equipo seleccionado)
        ├── lib/
        │   ├── types.ts               # Tipos TS espejo de los contratos JSON
        │   ├── api.ts                 # Fetch tipado a los 3 endpoints
        │   └── format.ts              # Formateo de temperatura (2 dec.) y hora (HH:MM)
        └── components/
            ├── EquipmentTable.svelte  # Tabla de equipos, fila roja si tiene_eventos, selección
            ├── TemperatureChart.svelte# Gráfico Chart.js (00:00–23:55 + línea horizontal límite)
            └── EventsList.svelte      # Lista de eventos fuera de límite
C. Contratos JSON de los tres endpoints
1. GET /api/equipos

Devuelve la lista de equipos con sus estadísticas diarias calculadas en backend y el indicador de eventos.

json
[
  {
    "equipo_id": "EQ_01",
    "local": "Local Norte",
    "nombre": "Camara de congelados",
    "tipo": "congelado",
    "limite_c": -15.0,
    "ultima_temperatura_c": -19.46,
    "minima_c": -21.18,
    "maxima_c": -12.22,
    "promedio_c": -19.68986111111111,
    "cantidad_lecturas": 288,
    "tiene_eventos": true,
    "cantidad_eventos": 1
  }
]
2. GET /api/equipos/{equipo_id}/lecturas

Devuelve los metadatos del equipo y su serie temporal completa ordenada cronológicamente (00:00:00 a 23:55:00).

  Si equipo_id no existe, responde 404 Not Found con { "detail": "Equipment '<id>' not found" }.

json
{
  "equipo": {
    "equipo_id": "EQ_01",
    "local": "Local Norte",
    "nombre": "Camara de congelados",
    "tipo": "congelado",
    "limite_c": -15.0
  },
  "lecturas": [
    {
      "fecha_hora": "2026-12-15 00:00:00",
      "temperatura_c": -19.94
    },
    {
      "fecha_hora": "2026-12-15 00:05:00",
      "temperatura_c": -19.63
    }
  ]
}
3. GET /api/eventos

Devuelve todos los eventos fuera de límite ordenados por inicio ascendente (desempate por equipo_id).

Ejemplo de evento cerrado:

json
[
  {
    "equipo_id": "EQ_03",
    "local": "Local Centro",
    "nombre": "Camara de carnes",
    "limite_c": 8.0,
    "inicio": "2026-12-15 09:30:00",
    "fin": "2026-12-15 09:50:00",
    "duracion_minutos": 20.0,
    "estado": "cerrado"
  }
]

Ejemplo de evento abierto (sin lectura de retorno):

json
{
  "equipo_id": "EQ_99",
  "local": "Local Demo",
  "nombre": "Vitrina prueba",
  "limite_c": 8.0,
  "inicio": "2026-12-15 23:45:00",
  "fin": null,
  "duracion_minutos": null,
  "estado": "abierto"
}
D. Estrategia concreta de testing
Nivel A — Tests unitarios con datos pequeños y controlados (backend/tests/test_analytics.py)

Prueban directamente las funciones puras de analytics.py sin depender de los CSV reales:


  
Temperatura exactamente igual al límite (== limite_c): no dispara evento (regla estricta >).

  
Temperatura sobre el límite (> limite_c): dispara evento en el límite exacto (ej. 8.01 vs 8.0, y en negativos -14.99 vs -15.0).

  
Evento de una sola lectura sobre el límite: dura exactamente el intervalo hasta la siguiente lectura <= limite_c (ej. 5 minutos).

  
Múltiples lecturas consecutivas sobre el límite: se consolidan en un único evento continuo.

  
Múltiples eventos separados en el mismo equipo: se detectan de forma independiente cuando hay al menos una lectura <= limite_c entre ellos (incluyendo retorno exactamente igual al límite).

  
Evento abierto (sin lectura de retorno): devuelve fin=None, duracion_minutos=None, estado="abierto".

  
Duración exacta en minutos: valida cálculos en distintos intervalos (5, 20, 45, 65 min) con pytest.approx.

  
Independencia entre equipos: eventos simultáneos o superpuestos en equipos distintos con límites distintos no se mezclan.

  
Cálculos de mínima, máxima, última y promedio: verifica que el promedio se calcule sin redondeo previo usando pytest.approx(..., abs=1e-6).

  
Validación de conteo de lecturas y errores: comportamiento controlado ante lecturas desordenadas o vacías.

  
Nivel B — Tests de integración con los CSV originales (backend/tests/test_integration.py)

Validan loader.py y los 3 endpoints vía fastapi.testclient.TestClient sobre equipos.csv y lecturas.csv:


  
Integridad del dataset cargado: 6 equipos, 288 lecturas por equipo (1.728 totales), fecha única 2026-12-15, orden cronológico intacto.

  
GET /api/equipos: status 200, 6 elementos, estadísticas exactas (pytest.approx) para cada equipo y tiene_eventos == True exactamente en EQ_01, EQ_03 y EQ_05.

  
GET /api/equipos/{equipo_id}/lecturas: status 200 con 288 lecturas (00:00:00 a 23:55:00) para un equipo válido, y 404 para un equipo_id inexistente.

  
GET /api/eventos: status 200, exactamente 3 eventos ordenados cronológicamente:
  
  

  
EQ_03: 09:30:00 → 09:50:00, 20.0 min, "cerrado"

  
EQ_01: 13:10:00 → 13:55:00, 45.0 min, "cerrado"

  
EQ_05: 18:00:00 → 19:05:00, 65.0 min, "cerrado"

  

  

¿Apruebas esta especificación para comenzar el Incremento 1: entorno virtual del backend, instalación de dependencias (fastapi, uvicorn, pytest, httpx), models.py, loader.py y analytics.py?







Apruebo la arquitectura y los contratos JSON propuestos.
Comienza con el Incremento 1







Instalando las dependencias del backend en backend\.venv (fastapi, uvicorn, pytest, httpx). En cuanto termine, ejecutaré una verificación rápida de loader.py y analytics.py sobre los CSV reales y reportaré el resultado del Incremento 1.

Incremento 1 completado y verificado.

Archivos creados

  
requirements.txt: fastapi, uvicorn, pytest, httpx instalados en backend/.venv (Python 3.11.4).

  
init.py

  
models.py: dataclasses de dominio (Equipment, Reading, Dataset) y schemas Pydantic espejo de los contratos JSON acordados (EquipmentSummary, EquipmentReadingsResponse, OutOfLimitEvent con estado: "cerrado" | "abierto").

  
loader.py: lectura y validación estructural de ambos CSV (DataValidationError), más validate_production_dataset separada para verificar 6 equipos, 288 lecturas/equipo y fecha 2026-12-15.

  
analytics.py: funciones puras detect_equipment_events, detect_all_events y compute_equipment_summary sin redondeo intermedio y con verificación de orden cronológico.

  
Verificación ejecutada

Se ejecutó load_dataset, compute_equipment_summary y detect_all_events sobre equipos.csv y lecturas.csv:


  
6 equipos y 288 lecturas por equipo validados sin errores.

  
3 eventos cerrados detectados en orden cronológico: EQ_03 (09:30:00 → 09:50:00, 20.0 min), EQ_01 (13:10:00 → 13:55:00, 45.0 min) y EQ_05 (18:00:00 → 19:05:00, 65.0 min).

  

¿Apruebas continuar con el Incremento 2: tests unitarios de reglas de negocio y casos borde (backend/tests/test_analytics.py)? (Si prefieres avanzar más rápido dentro de la hora, también puedo implementar junto con esto el Incremento 3: main.py de FastAPI + tests de integración).








Procede con el Incremento 2








Incremento 2 completado y verificado.

Archivos creados

  
init.py

  
test_analytics.py: 12 tests unitarios (Nivel A) sobre datos pequeños y controlados con tolerancias explícitas (pytest.approx), cubriendo:
  
  

  
Temperatura exactamente igual al límite (positivos y negativos, sin disparar evento).

  
Temperatura estrictamente sobre el límite (-14.99 > -15.0).

  
Evento de una sola lectura sobre el límite.

  
Múltiples lecturas consecutivas consolidadas en un solo evento.

  
Múltiples eventos separados en el mismo equipo (incluyendo retorno exacto al límite).

  
Evento abierto sin lectura de retorno (fin=None, duracion_minutos=None, estado="abierto").

  
Evento iniciado en la primera lectura del día.

  
Independencia entre equipos (incluyendo nombres duplicados en distintos locales) y orden cronológico ascendente.

  
Cálculo de última, mínima, máxima, promedio sin redondeo intermedio y conteo de lecturas.

  
Errores explícitos ante lecturas desordenadas o vacías.

  

  
Resultado de ejecución

backend\.venv\Scripts\python.exe -m pytest tests/test_analytics.py -v:


  
12 passed in 0.21s.

  

¿Apruebas continuar con el Incremento 3: API REST en FastAPI (backend/app/main.py) y tests de integración con los CSV originales (backend/tests/test_integration.py)?

Apruebo, procede con el Incremento 3

Incremento 3 completado y verificado.

Archivos creados

  
main.py: aplicación FastAPI (create_app + instancia app) con CORS para Vite (localhost:5173), carga y validación en memoria al iniciar, y los 3 endpoints:
  
  

  
GET /api/equipos

  
GET /api/equipos/{equipo_id}/lecturas (con 404 explícito para IDs inexistentes)

  
GET /api/eventos

  

  
test_integration.py: 5 tests de integración (Nivel B) sobre equipos.csv y lecturas.csv validando integridad de los CSV, estadísticas exactas de los 6 equipos, serie temporal de 288 lecturas, 404 y los 3 eventos reales en orden cronológico.

  
Resultado de ejecución

backend\.venv\Scripts\python.exe -m pytest -v:


  
17 passed in 0.71s (12 unitarios + 5 de integración).

  
Siguiente paso propuesto — Incremento 4 (Frontend base + Tabla de equipos + Lista de eventos)

Para el Incremento 4 crearemos el proyecto en frontend/ con:


  
Dependencias a instalar: svelte, @sveltejs/vite-plugin-svelte, vite, typescript, svelte-check (build, compilación Svelte y verificación de tipos) y chart.js (para el gráfico del Incremento 5).

  
Proxy /api → http://127.0.0.1:8000 en vite.config.ts.

  
Cliente API tipado (src/lib/api.ts, src/lib/types.ts, src/lib/format.ts con formateo a 2 decimales y HH:MM sin conversión de timezone).

  
EquipmentTable.svelte (resaltado en rojo cuando tiene_eventos === true, selección de equipo, identificación local + nombre + equipo_id) y EventsList.svelte (incluyendo soporte visual para eventos abierto y cerrado).

  

¿Apruebas instalar estas dependencias e iniciar el Incremento 4? (Si prefieres, puedo incluir también TemperatureChart.svelte del Incremento 5 en este mismo bloque para llegar antes a la prueba end-to-end).





Perfecto, apruebo la instalación de esas dependencias e inciar el Incremento 4 en conjunto con el Incremento 5








Incrementos 4 y 5 completados y verificados.

Archivos creados en frontend/

  
Configuración y build: package.json, tsconfig.json, vite.config.ts (proxy /api → http://127.0.0.1:8000), svelte.config.js, index.html, main.ts, app.css.

  
Capa de datos y presentación (sin cálculos de negocio):
  
  

  
types.ts: contratos tipados espejo de los 3 endpoints.

  
format.ts: redondeo exclusivamente visual a 2 decimales (formatTemperature), extracción de HH:MM por slicing sin new Date() (formatTime), duración explícita para eventos abiertos (formatDuration) e identificación inequívoca local — nombre (equipo_id) (formatEquipmentLabel).

  
api.ts: cliente tipado con manejo explícito de errores HTTP.

  

  
Componentes Svelte:
  
  

  
EquipmentTable.svelte: tabla de los 6 equipos, filas en rojo cuando tiene_eventos === true y selección por clic.

  
TemperatureChart.svelte: gráfico Chart.js del día completo (00:00–23:55, 288 lecturas), línea horizontal roja punteada en limite_c, puntos rojos sobre el límite y selector sincronizado con la tabla.

  
EventsList.svelte: lista cronológica de eventos con soporte para estado cerrado y abierto (En curso / Sin retorno) y selección rápida al hacer clic.

  
App.svelte: orquestación, estados de carga/error y protección contra respuestas fuera de orden al cambiar de equipo.

  

  
Verificaciones ejecutadas

  
npm --prefix frontend run check: 0 errors, 0 warnings.

  
npm --prefix frontend run build: built in 1.23s sin errores.

  

¿Apruebas avanzar al Incremento 6: verificación end-to-end (backend + frontend en vivo), .gitignore, README.md (máximo 5 líneas) y NOTAS.md?
(Nota: recuerda que para que puedas abrir la app tú mismo en tu navegador local, si deseas que deje los servidores corriendo en segundo plano, tendré que iniciarlos fuera del sandbox.)

Perfecto, avanza al Incremento 6

Incremento 6 completado y verificado. Proyecto listo para revisión y entrega.

Archivos creados en este incremento

  
README.md: exactamente 5 líneas con los comandos de instalación, ejecución local y tests.

  
NOTAS.md: respuestas concretas a las 3 preguntas de Enunciado.md basadas en las decisiones reales de esta sesión.

  
pytest.ini: permite ejecutar pytest directamente desde la raíz del repositorio.

  
.gitignore: excluye .venv/, node_modules/, dist/, __pycache__/ y .pytest_cache/.

  
Verificaciones finales ejecutadas

  
Suite completa de tests (backend\.venv\Scripts\python.exe -m pytest -v): 17 passed in 0.69s (12 unitarios sintéticos + 5 de integración sobre los CSV originales).

  
Servidor FastAPI en vivo (uvicorn):
  
  

  
GET /api/equipos → 200 OK (6 equipos, con alerta en EQ_01, EQ_03, EQ_05).

  
GET /api/equipos/EQ_01/lecturas → 200 OK (288 lecturas, 2026-12-15 00:00:00 a 2026-12-15 23:55:00).

  
GET /api/eventos → 200 OK (3 eventos: EQ_03: 20.0 min, EQ_01: 45.0 min, EQ_05: 65.0 min, todos cerrado).

  

  
Frontend (svelte-check y vite build): 0 errores, 0 advertencias.

  
Regla de README: verificado en 5 líneas.

  
Integridad de datos: equipos.csv y lecturas.csv permanecen intactos.

  
Pendiente para tu entrega final

  
Revisar NOTAS.md y ajustar cualquier detalle con tu propia voz si lo deseas.

  
Probar la app en tu navegador: si quieres que deje levantados uvicorn (puerto 8000) y vite (puerto 5173) fuera del sandbox para que la inspecciones en http://localhost:5173, dime y los inicio; o puedes ejecutar los comandos de README.md en dos terminales.

  
Exportar la conversación completa sin editar e incluirla junto con AGENTS.md en tu repositorio público de GitHub.