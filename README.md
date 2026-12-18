# ARA 1770 — Speedrunning Split Tracker

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Splits, golds and sum-of-best against your PB.**

## What it does

Speedrun splits, segments and PB tracker — local and private. Enter the numbers in the web UI or a JSON file; the core computes the summary, a recommendation and the chart — all locally, standard library only, zero dependencies.

## Demo (deterministic, offline)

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

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run

```sh
./bin/ara1770 demo
./bin/ara1770 splits exemplo/splits.json
./bin/ara1770 grafico assets/grafico.svg
./bin/ara1770 serve   # http://127.0.0.1:17700
```

The interface is trilingual (EN/PT/ES) with a visible selector; English is the default and the choice is saved in localStorage.

## API

| Route | Description |
|---|---|
| `GET /` | Trilingual web UI |
| `GET /api/health` | `{"ok":true,"agente":"ara1770","porta":17700}` |
| `GET /api/demo` | Deterministic demo result |
| `POST /api/splits` | JSON input (see `exemplo/splits.json`) → summary JSON |

## Tests

```sh
make check   # tests + deterministic chart diff + demo + example
```

## Privacy

The server binds only to `127.0.0.1:17700`. No external network, no CDN, no telemetry; your numbers never leave this machine.

## Honest limits

Manual split times can drift from in-game timing; always follow your community's timing and verification rules.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
