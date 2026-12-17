import type {
  EquipmentReadingsResponse,
  EquipmentSummary,
  OutOfLimitEvent,
} from './types';

async function fetchJson<T>(url: string): Promise<T> {
  const response = await fetch(url);
  if (!response.ok) {
    let detail = `HTTP ${response.status}`;
    try {
      const body = (await response.json()) as { detail?: string };
      if (body.detail) {
        detail = body.detail;
      }
    } catch {
      // Keep generic HTTP status if response body is not JSON
    }
    throw new Error(`Error al consultar ${url}: ${detail}`);
  }
  return (await response.json()) as T;
}

export function fetchEquipos(): Promise<EquipmentSummary[]> {
  return fetchJson<EquipmentSummary[]>('/api/equipos');
}

export function fetchEquipoLecturas(
  equipoId: string
): Promise<EquipmentReadingsResponse> {
  return fetchJson<EquipmentReadingsResponse>(
    `/api/equipos/${encodeURIComponent(equipoId)}/lecturas`
  );
}

export function fetchEventos(): Promise<OutOfLimitEvent[]> {
  return fetchJson<OutOfLimitEvent[]>('/api/eventos');
}

