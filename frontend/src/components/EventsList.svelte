<script lang="ts">
  import {
    formatDuration,
    formatEquipmentLabel,
    formatTemperature,
    formatTime,
  } from '../lib/format';
  import type { OutOfLimitEvent } from '../lib/types';

  interface Props {
    eventos: OutOfLimitEvent[];
    selectedEquipoId: string | null;
    onSelect: (equipoId: string) => void;
  }

  let { eventos, selectedEquipoId, onSelect }: Props = $props();
</script>

<section class="card" aria-labelledby="eventos-heading">
  <h2 id="eventos-heading">Eventos fuera de límite ({eventos.length})</h2>

  {#if eventos.length === 0}
    <div class="state-box">No se registraron eventos fuera de límite.</div>
  {:else}
    <div class="table-wrapper">
      <table>
        <thead>
          <tr>
            <th>Equipo</th>
            <th class="num">Límite</th>
            <th>Inicio</th>
            <th>Fin</th>
            <th class="num">Duración</th>
            <th>Estado</th>
          </tr>
        </thead>
        <tbody>
          {#each eventos as ev (`${ev.equipo_id}-${ev.inicio}`)}
            <tr
              class="clickable"
              class:selected={selectedEquipoId === ev.equipo_id}
              onclick={() => onSelect(ev.equipo_id)}
            >
              <td>{formatEquipmentLabel(ev)}</td>
              <td class="num">{formatTemperature(ev.limite_c)}</td>
              <td>{formatTime(ev.inicio)}</td>
              <td>{ev.fin ? formatTime(ev.fin) : 'En curso'}</td>
              <td class="num">{formatDuration(ev.duracion_minutos)}</td>
              <td>
                {#if ev.estado === 'abierto'}
                  <span class="badge badge-open">abierto</span>
                {:else}
                  <span class="badge badge-closed">cerrado</span>
                {/if}
              </td>
            </tr>
          {/each}
        </tbody>
      </table>
    </div>
  {/if}
</section>

