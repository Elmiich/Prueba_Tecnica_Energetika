<script lang="ts">
  import { onDestroy } from 'svelte';
  import {
    CategoryScale,
    Chart,
    Legend,
    LinearScale,
    LineController,
    LineElement,
    PointElement,
    Tooltip,
  } from 'chart.js';
  import { formatEquipmentLabel, formatTemperature, formatTime } from '../lib/format';
  import type { EquipmentReadingsResponse, EquipmentSummary } from '../lib/types';

  Chart.register(
    CategoryScale,
    LinearScale,
    LineController,
    LineElement,
    PointElement,
    Tooltip,
    Legend
  );

  interface Props {
    equipos: EquipmentSummary[];
    selectedEquipoId: string | null;
    readingsData: EquipmentReadingsResponse | null;
    loading: boolean;
    error: string | null;
    onSelect: (equipoId: string) => void;
  }

  let { equipos, selectedEquipoId, readingsData, loading, error, onSelect }: Props = $props();

  let canvasEl: HTMLCanvasElement | undefined = $state();
  let chartInstance: Chart | null = null;

  function renderChart(canvas: HTMLCanvasElement, data: EquipmentReadingsResponse): void {
    if (chartInstance) {
      chartInstance.destroy();
      chartInstance = null;
    }

    const labels = data.lecturas.map((item) => formatTime(item.fecha_hora));
    const temperatures = data.lecturas.map((item) => item.temperatura_c);
    const limit = data.equipo.limite_c;
    const limitSeries = data.lecturas.map(() => limit);

    const pointColors = temperatures.map((temp) => (temp > limit ? '#dc2626' : '#2563eb'));
    const pointRadii = temperatures.map((temp) => (temp > limit ? 3.5 : 0));

    chartInstance = new Chart(canvas, {
      type: 'line',
      data: {
        labels,
        datasets: [
          {
            label: `Temperatura (${data.equipo.equipo_id})`,
            data: temperatures,
            borderColor: '#2563eb',
            backgroundColor: 'rgba(37, 99, 235, 0.1)',
            borderWidth: 2,
            tension: 0.1,
            pointBackgroundColor: pointColors,
            pointBorderColor: pointColors,
            pointRadius: pointRadii,
            pointHoverRadius: 5,
          },
          {
            label: `Límite (${formatTemperature(limit)})`,
            data: limitSeries,
            borderColor: '#dc2626',
            borderWidth: 2,
            borderDash: [6, 6],
            pointRadius: 0,
            pointHoverRadius: 0,
            fill: false,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: {
          mode: 'index',
          intersect: false,
        },
        plugins: {
          legend: {
            position: 'top',
          },
          tooltip: {
            callbacks: {
              title: (items) => {
                const idx = items[0]?.dataIndex;
                if (idx === undefined) return '';
                return data.lecturas[idx]?.fecha_hora ?? '';
              },
              label: (ctx) => {
                const value = ctx.parsed.y;
                if (value === null || value === undefined) return '';
                return `${ctx.dataset.label}: ${formatTemperature(value)}`;
              },
            },
          },
        },
        scales: {
          x: {
            title: {
              display: true,
              text: 'Hora del día (00:00 – 23:55)',
            },
            ticks: {
              autoSkip: false,
              callback: (_value, index) => {
                // Show tick every hour (12 readings * 5 min = 60 min) plus last reading 23:55
                const label = labels[index];
                if (!label) return '';
                if (index % 12 === 0 || index === labels.length - 1) {
                  return label;
                }
                return '';
              },
              maxRotation: 0,
            },
          },
          y: {
            title: {
              display: true,
              text: 'Temperatura (°C)',
            },
          },
        },
      },
    });
  }

  $effect(() => {
    if (canvasEl && readingsData) {
      renderChart(canvasEl, readingsData);
    }
  });

  onDestroy(() => {
    if (chartInstance) {
      chartInstance.destroy();
      chartInstance = null;
    }
  });

  function handleSelectChange(event: Event): void {
    const target = event.currentTarget as HTMLSelectElement;
    onSelect(target.value);
  }
</script>

<section class="card" aria-labelledby="chart-heading">
  <div class="chart-header">
    <div>
      <h2 id="chart-heading">Gráfico de temperatura del día completo</h2>
      {#if readingsData}
        <p class="muted" style="margin: 0.15rem 0 0;">
          {formatEquipmentLabel(readingsData.equipo)} · {readingsData.lecturas.length} lecturas
        </p>
      {/if}
    </div>

    <div class="chart-controls">
      <label for="equipment-select">Equipo:</label>
      <select
        id="equipment-select"
        value={selectedEquipoId ?? ''}
        onchange={handleSelectChange}
        disabled={equipos.length === 0}
      >
        {#each equipos as eq (eq.equipo_id)}
          <option value={eq.equipo_id}>
            {formatEquipmentLabel(eq)}{eq.tiene_eventos ? ' [Alerta]' : ''}
          </option>
        {/each}
      </select>
    </div>
  </div>

  {#if error}
    <div class="state-box state-error" role="alert">{error}</div>
  {:else if loading && !readingsData}
    <div class="state-box">Cargando lecturas del equipo...</div>
  {:else if readingsData}
    <div class="chart-container">
      <canvas bind:this={canvasEl} aria-label="Gráfico de temperatura del equipo seleccionado"></canvas>
    </div>
  {/if}
</section>

