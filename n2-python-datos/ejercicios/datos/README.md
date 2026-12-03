Valores sintéticos (inventados para el curso, no son el dataset real de producción), pero con
nombres de columna y rangos de valores inspirados en el contrato real del plugin `ml37` de
`models-integrations-itacly` (sensores de una prensa de vino): `ps1` = presión en bar
(~150-170 reales), `ts1` = temperatura en °C (~35-38 reales), `vs1` = vibración en mm/s
(~0.5-0.6 reales). `cycle_id` agrupa lecturas de un mismo ciclo de prensado, `t` es el tiempo en
segundos dentro del ciclo.

`lecturas_sensores.csv` tiene 2 errores deliberados para practicar validación: un valor de texto
donde debería haber un número, y un valor vacío.
