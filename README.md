# Monitoreo de Temperatura
1. Instalar backend: `python -m venv backend/.venv` y `backend/.venv/Scripts/pip install -r backend/requirements.txt`
2. Iniciar API: `backend/.venv/Scripts/uvicorn app.main:app --app-dir backend --port 8000`
3. Iniciar frontend: `npm --prefix frontend install` y `npm --prefix frontend run dev`
4. Abrir `http://localhost:5173` (Tests: `backend/.venv/Scripts/python -m pytest -v`)

