export type EventStatus = 'cerrado' | 'abierto';

export interface EquipmentInfo {
  equipo_id: string;
  local: string;
  nombre: string;
  tipo: string;
  limite_c: number;
}

export interface EquipmentSummary extends EquipmentInfo {
  ultima_temperatura_c: number;
  minima_c: number;
  maxima_c: number;
  promedio_c: number;
  cantidad_lecturas: number;
  tiene_eventos: boolean;
  cantidad_eventos: number;
}

export interface ReadingItem {
  fecha_hora: string;
  temperatura_c: number;
}

export interface EquipmentReadingsResponse {
  equipo: EquipmentInfo;
  lecturas: ReadingItem[];
}

export interface OutOfLimitEvent {
  equipo_id: string;
  local: string;
  nombre: string;
  limite_c: number;
  inicio: string;
  fin: string | null;
  duracion_minutos: number | null;
  estado: EventStatus;
}

