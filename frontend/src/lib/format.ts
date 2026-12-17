import type { EquipmentInfo } from './types';

/**
 * Format temperature to 2 decimal places strictly for presentation.
 * All statistical calculations happen on unrounded values in the backend.
 */
export function formatTemperature(value: number): string {
  return `${value.toFixed(2)} °C`;
}

/**
 * Extract HH:MM directly from a naive timestamp string ("YYYY-MM-DD HH:MM:SS")
 * without invoking Date parsing to avoid browser timezone shifts.
 */
export function formatTime(fechaHora: string): string {
  const timePart = fechaHora.split(' ')[1];
  if (!timePart) {
    return fechaHora;
  }
  return timePart.slice(0, 5);
}

/**
 * Format duration in minutes, or return an explicit label when an event is open.
 */
export function formatDuration(minutes: number | null): string {
  if (minutes === null) {
    return 'Sin retorno';
  }
  return Number.isInteger(minutes) ? `${minutes} min` : `${minutes.toFixed(1)} min`;
}

/**
 * Build an unambiguous label combining local, nombre, and equipo_id.
 */
export function formatEquipmentLabel(
  equipment: Pick<EquipmentInfo, 'local' | 'nombre' | 'equipo_id'>
): string {
  return `${equipment.local} — ${equipment.nombre} (${equipment.equipo_id})`;
}

