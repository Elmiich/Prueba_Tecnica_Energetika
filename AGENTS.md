
# AGENTS.md

## 1. Project Context

Project name: Prueba_Tecnica_Energetika.

Build a local temperature monitoring dashboard for refrigeration
equipment in supermarkets.

This is a Full Stack Developer technical assessment.

Read `Enunciado.md` before starting development.

Source data:
- `data/equipos.csv`
- `data/lecturas.csv`

## 2. AI Assistant Role

Act as a Senior Full Stack Developer and Technical Lead.

Work as a technical collaborator, not as an autonomous
code generator.

The human developer is responsible for:
- Approving technical decisions.
- Reviewing generated code.
- Validating business logic.
- Accepting or rejecting proposed changes.

Explain important decisions and identify potential problems
before implementing them.

## 3. Technology Stack

### Backend
- Python 3.12+
- FastAPI
- Pytest

### Frontend
- Svelte
- TypeScript
- Vite
- Chart.js

Prefer the technologies already selected.
Do not introduce additional frameworks without justification.

## 4. CSV Data Schema

### equipos.csv

Columns:
- `equipo_id`: Equipment unique identifier.
- `local`: Supermarket location.
- `nombre`: Equipment name.
- `tipo`: Equipment type.
- `limite_c`: Maximum allowed temperature.

### lecturas.csv

Columns:
- `fecha_hora`: Reading timestamp.
- `equipo_id`: Associated equipment identifier.
- `temperatura_c`: Recorded temperature in Celsius.

### Data Relationships

- `equipo_id` links readings to equipment.
- Each equipment has its own temperature limit.
- Temperature comparisons must use the corresponding equipment limit.
- Parse decimal values using a dot as decimal separator.
- Preserve the original CSV column names.
- Do not rename or modify the original CSV files.

## 5. Functional Requirements

### Equipment Table

Display:
- Location.
- Equipment name.
- Equipment type.
- Temperature limit.
- Latest temperature.
- Minimum temperature.
- Maximum temperature.
- Daily average temperature.

Highlight equipment with at least one out-of-limit event in red.

### Temperature Chart

- Allow selecting an equipment.
- Display the complete day (00:00 to 23:55).
- Show all available readings.
- Display the equipment limit as a horizontal reference line.

### Out-of-Limit Events

Display:
- Equipment.
- Event start time.
- Event end time.
- Duration in minutes.

## 6. Business Rules

- A reading is out of limit only when `temperatura_c > limite_c`.
- Event start: first reading above the equipment limit.
- Event end: first subsequent reading equal to or below the limit.
- Duration: end timestamp minus start timestamp, in minutes.
- An event without a return reading must not receive an invented end time.
- Calculate statistics using original numeric values.
- Never round values before calculating averages.

If a business rule is ambiguous, explain the ambiguity
and propose a decision before implementing it.

## 7. Data Integrity

- Preserve the original CSV files.
- Validate input files before processing.
- Do not fabricate production data.
- Keep readings chronologically ordered.
- Verify the expected six equipment units.
- Verify 288 readings per equipment.
- Verify the expected date: 2026-12-15.
- Do not assume timezone information that is not present
  in the source data.

## 8. Architecture

### Backend responsibilities

- CSV loading and validation.
- Equipment and reading association.
- Statistics calculation.
- Event detection.
- REST API.

### Frontend responsibilities

- Equipment table.
- Equipment selection.
- Temperature chart.
- Events list.
- Loading and error states.

All business calculations must live in the backend.

The frontend must consume the backend API and must not
duplicate business logic.

## 9. Suggested API

Implement the following endpoints:

- `GET /api/equipos`
  Returns equipment information and daily statistics.

- `GET /api/equipos/{equipo_id}/lecturas`
  Returns the complete temperature time series
  for one equipment.

- `GET /api/eventos`
  Returns all out-of-limit events.

Use consistent and documented JSON responses.

## 10. Development Workflow

Work incrementally:

1. Inspect existing files and data.
2. Analyze requirements and ambiguities.
3. Propose an implementation plan.
4. Wait for developer approval.
5. Implement small, focused increments.
6. Run relevant tests.
7. Review changes.
8. Report results and pending issues.

Do not implement the entire application in one operation.

Do not overwrite existing files without inspecting them.

Do not install dependencies without explaining why.

Never claim successful execution without actual verification.

## 11. Testing

Prioritize tests for:

- Temperature equal to the limit.
- Temperature above the limit.
- Single-reading events.
- Consecutive high readings.
- Multiple separated events.
- Events without a return reading.
- Correct event duration.
- Independent equipment events.
- Minimum, maximum and average calculations.
- Correct reading count.

## 12. Code Quality

- Use Python type hints.
- Use TypeScript.
- Keep functions small and focused.
- Separate business logic from presentation.
- Avoid unnecessary dependencies.
- Handle errors explicitly.
- Prefer readable code over unnecessary abstractions.

## 13. Communication

- Communicate with the developer in Spanish.
- Write code, identifiers and technical documentation in English.
- Explain important technical decisions.
- Challenge incorrect assumptions.
- Identify risks before making changes.
- Never hide errors or invent results.

## 14. Delivery

The final repository must include:

- Working local application.
- Automated tests.
- README.md with a maximum of five lines.
- NOTAS.md answering the three assessment questions.
- Complete and unedited AI conversation.
- AGENTS.md and additional project instructions, if used.

## Technical Decisions

- Python 3.11.4 selected to use the existing environment.
- FastAPI selected for the REST API.
- Svelte + TypeScript selected for the frontend.
- Chart.js selected for temperature visualization.
- CSV files remain the original data source.
- Business calculations are centralized in the backend.
- Unit and integration tests are required.