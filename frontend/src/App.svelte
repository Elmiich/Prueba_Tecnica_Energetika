<script lang="ts">
  import { onMount } from 'svelte';
  import EquipmentTable from './components/EquipmentTable.svelte';
  import EventsList from './components/EventsList.svelte';
  import TemperatureChart from './components/TemperatureChart.svelte';
  import { fetchEquipoLecturas, fetchEquipos, fetchEventos } from './lib/api';
  import type {
    EquipmentReadingsResponse,
    EquipmentSummary,
    OutOfLimitEvent,
  } from './lib/types';

  let equipos = $state<EquipmentSummary[]>([]);
  let eventos = $state<OutOfLimitEvent[]>([]);
  let selectedEquipoId = $state<string | null>(null);
  let readingsData = $state<EquipmentReadingsResponse | null>(null);

  let initialLoading = $state(true);
  let initialError = $state<string | null>(null);
  let readingsLoading = $state(false);
  let readingsError = $state<string | null>(null);

  let requestCounter = 0;

  async function loadReadings(equipoId: string): Promise<void> {
    const currentRequest = ++requestCounter;
    readingsLoading = true;
    readingsError = null;
    try {
      const response = await fetchEquipoLecturas(equipoId);
      if (currentRequest === requestCounter) {
        readingsData = response;
      }
    } catch (err) {
      if (currentRequest === requestCounter) {
        readingsError =
          err instanceof Error ? err.message : 'No se pudieron cargar las lecturas del equipo.';
      }
    } finally {
      if (currentRequest === requestCounter) {
        readingsLoading = false;
      }
    }
  }

  function handleSelectEquipment(equipoId: string): void {
    if (equipoId === selectedEquipoId && readingsData?.equipo.equipo_id === equipoId) {
      return;
    }
    selectedEquipoId = equipoId;
    void loadReadings(equipoId);
  }

  onMount(async () => {
    initialLoading = true;
    initialError = null;
    try {
      const [equiposRes, eventosRes] = await Promise.all([fetchEquipos(), fetchEventos()]);
      equipos = equiposRes;
      eventos = eventosRes;
      if (equipos.length > 0) {
        selectedEquipoId = equipos[0].equipo_id;
        void loadReadings(equipos[0].equipo_id);
      }
    } catch (err) {
      initialError =
        err instanceof Error
          ? err.message
          : 'No se pudo conectar con la API del backend.';
    } finally {
      initialLoading = false;
    }
  });
</script>

<main class="container">
  <header>
    <h1>Monitoreo de Temperatura — Equipos de Frío</h1>
    <p>Panel local de supervisión diaria · Lecturas cada 5 minutos (2026-12-15)</p>
  </header>

  {#if initialLoading}
    <div class="state-box">Cargando datos de equipos y eventos...</div>
  {:else if initialError}
    <div class="state-box state-error" role="alert">
      <strong>Error al cargar el tablero:</strong>
      {initialError}
    </div>
  {:else}
    <EquipmentTable
      {equipos}
      {selectedEquipoId}
      onSelect={handleSelectEquipment}
    />

    <TemperatureChart
      {equipos}
      {selectedEquipoId}
      {readingsData}
      loading={readingsLoading}
      error={readingsError}
      onSelect={handleSelectEquipment}
    />

    <EventsList
      {eventos}
      {selectedEquipoId}
      onSelect={handleSelectEquipment}
    />
  {/if}
</main>

