# Prueba técnica: Full Stack Developer (1 hora)

## Qué queremos ver

Este cargo trabaja todos los días con un asistente de IA (Claude Code u otro). En esta prueba **nos importa tanto cómo trabajas con la IA como el resultado**: cómo le das contexto, cómo revisas lo que te entrega y qué corriges tú.

Tienes **60 minutos** de trabajo. Si no alcanzas a terminar todo, entrega lo que tengas: preferimos algo pequeño que funcione y esté bien revisado.

## Contexto

Monitoreamos la temperatura de equipos de frío en supermercados. Cada equipo envía una lectura cada 5 minutos.

Te enviamos dos archivos:

- **`equipos.csv`**: 6 equipos en 3 locales, con su tipo y su límite de temperatura.
  Columnas: `equipo_id, local, nombre, tipo, limite_c`
- **`lecturas.csv`**: las lecturas de un día completo (15-12-2026), cada 5 minutos, de los 6 equipos.
  Columnas: `fecha_hora, equipo_id, temperatura_c`

Los datos están limpios: no faltan lecturas, no hay duplicados y vienen ordenados. El decimal es punto. Ojo: si abres el CSV en Excel en español puede mostrar algunas temperaturas como fechas; eso es Excel, el archivo está bien.

## Qué construir

Una página web local (cualquier lenguaje y librería) que muestre:

1. **Tabla de equipos**: local, nombre, tipo, límite, última temperatura, mínima, máxima y promedio del día.
2. **Gráfico del día completo** (00:00 a 23:55) del equipo que se elija, con una línea horizontal en su límite.
3. **Eventos fuera de límite**: una lista con cada vez que un equipo estuvo **sobre** su límite. Para cada evento: equipo, hora de inicio, hora de fin y duración en minutos.
   - **Inicio:** la primera lectura sobre el límite.
   - **Fin:** la primera lectura que vuelve a estar igual o bajo el límite.
   - **Duración:** fin menos inicio.
   - En la tabla del punto 1, marca en rojo los equipos que tuvieron al menos un evento.

## Qué entregar

En un repositorio público de GitHub:

1. **El código** con un `README.md` corto: cómo se corre, en 5 líneas o menos.
2. **La conversación completa con tu asistente de IA**, sin editar:
   - En Claude Code: el comando `/export` guarda la conversación en un archivo. Súbelo al repositorio.
   - En otra herramienta: exporta o copia el chat completo en un archivo `.md` o `.txt`.
   - Si usaste un `CLAUDE.md` u otro archivo de instrucciones, inclúyelo.
3. **`NOTAS.md`** con 3 respuestas breves:
   - ¿Qué le corregiste o rechazaste a la IA, y por qué?
   - ¿Cómo comprobaste que los eventos fuera de límite están bien calculados?
   - Si tuvieras una hora más, ¿qué harías?

## Plazo

60 minutos desde que recibes este correo, más 15 minutos para subir el repositorio. Responde a este correo con el link.

## Cómo evaluamos

- Que funcione y que los números sean correctos.
- Cómo trabajas con la IA: el contexto que le das, si revisas y pruebas lo que entrega, y qué decides tú.
- Que el código y el README se entiendan.

No evaluamos el diseño visual. Puedes usar las librerías y los asistentes de IA que quieras.
