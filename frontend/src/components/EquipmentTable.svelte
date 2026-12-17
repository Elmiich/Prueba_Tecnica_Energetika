<script lang="ts">
  import { formatTemperature } from '../lib/format';
  import type { EquipmentSummary } from '../lib/types';

  interface Props {
    equipos: EquipmentSummary[];
    selectedEquipoId: string | null;
    onSelect: (equipoId: string) => void;
  }

  let { equipos, selectedEquipoId, onSelect }: Props = $props();
</script>

<section class="card" aria-labelledby="equipos-heading">
  <h2 id="equipos-heading">Resumen de equipos (2026-12-15)</h2>
  <p class="muted" style="margin-top: 0; margin-bottom: 0.75rem;">
    Haz clic en un equipo para ver su curva diaria de temperatura. Los equipos marcados en rojo
    registraron al menos un evento sobre su límite.
  </p>

  <div class="table-wrapper">
    <table>
      <thead>
        <tr>
          <th>Local</th>
          <th>Equipo</th>
          <th>ID</th>
          <th>Tipo</th>
          <th class="num">Límite</th>
          <th class="num">Última</th>
          <th class="num">Mínima</th>
          <th class="num">Máxima</th>
          <th class="num">Promedio</th>
          <th class="num">Eventos</th>
        </tr>
      </thead>
      <tbody>
        {#each equipos as eq (eq.equipo_id)}
          <tr
            class="clickable"
            class:has-events={eq.tiene_eventos}
            class:selected={selectedEquipoId === eq.equipo_id}
            onclick={() => onSelect(eq.equipo_id)}
          >
            <td>{eq.local}</td>
            <td><strong>{eq.nombre}</strong></td>
            <td><code>{eq.equipo_id}</code></td>
            <td>{eq.tipo}</td>
            <td class="num">{formatTemperature(eq.limite_c)}</td>
            <td class="num">{formatTemperature(eq.ultima_temperatura_c)}</td>
            <td class="num">{formatTemperature(eq.minima_c)}</td>
            <td class="num">{formatTemperature(eq.maxima_c)}</td>
            <td class="num">{formatTemperature(eq.promedio_c)}</td>
            <td class="num">
              {#if eq.tiene_eventos}
                <span class="badge badge-danger">{eq.cantidad_eventos}</span>
              {:else}
                <span class="badge badge-ok">0</span>
              {/if}
            </td>
          </tr>
        {/each}
      </tbody>
    </table>
  </div>
</section>

