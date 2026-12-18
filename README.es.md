# ARA 1770 — Rastreador de Splits de Speedrun

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Splits, golds y suma de mejores contra tu PB.**

## Qué hace

Rastreador de splits, segmentos y PB de speedrun — local y privado. Ingresa los números en la interfaz web o en un archivo JSON; el núcleo calcula el resumen, una recomendación y el gráfico — todo localmente, solo biblioteca estándar, cero dependencias.

## Demo (determinista, offline)

```text
delta +1:35
possible_save 3:00
gold_pct 4/18 · 22%
consistency 69
pb_out 1:02:00
current_out 1:03:35
sum_best_out 59:00
resets_out 23
recommendation @rec_close_to_pb
```

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

```sh
./bin/ara1770 demo
./bin/ara1770 splits exemplo/splits.json
./bin/ara1770 grafico assets/grafico.svg
./bin/ara1770 serve   # http://127.0.0.1:17700
```

La interfaz es trilingüe (EN/PT/ES) con selector visible; el inglés es el predeterminado y la elección se guarda en localStorage.

## API

| Ruta | Descripción |
|---|---|
| `GET /` | Interfaz web trilingüe |
| `GET /api/health` | `{"ok":true,"agente":"ara1770","porta":17700}` |
| `GET /api/demo` | Resultado de la demo determinista |
| `POST /api/splits` | JSON de entrada (ver `exemplo/splits.json`) → JSON de resumen |

## Pruebas

```sh
make check   # pruebas + diff del gráfico determinista + demo + ejemplo
```

## Privacidad

El servidor escucha solo en `127.0.0.1:17700`. Sin red externa, sin CDN, sin telemetría; tus números nunca salen de esta máquina.

## Límites honestos

Los tiempos manuales de split pueden diferir del tiempo del juego; sigue siempre las reglas de cronometraje y verificación de tu comunidad.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
