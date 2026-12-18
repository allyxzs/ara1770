# ARA 1770 — Rastreador de Splits de Speedrun

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Splits, golds e soma dos melhores contra o seu PB.**

## O que faz

Rastreador de splits, segmentos e PB de speedrun — local e privado. Informe os números na interface web ou num arquivo JSON; o núcleo calcula o resumo, uma recomendação e o gráfico — tudo localmente, só biblioteca padrão, zero dependências.

## Demo (determinística, offline)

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

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```sh
./bin/ara1770 demo
./bin/ara1770 splits exemplo/splits.json
./bin/ara1770 grafico assets/grafico.svg
./bin/ara1770 serve   # http://127.0.0.1:17700
```

A interface é trilíngue (EN/PT/ES) com seletor visível; inglês é o padrão e a escolha fica salva em localStorage.

## API

| Rota | Descrição |
|---|---|
| `GET /` | Interface web trilíngue |
| `GET /api/health` | `{"ok":true,"agente":"ara1770","porta":17700}` |
| `GET /api/demo` | Resultado da demo determinística |
| `POST /api/splits` | JSON de entrada (veja `exemplo/splits.json`) → JSON de resumo |

## Testes

```sh
make check   # testes + diff do gráfico determinístico + demo + exemplo
```

## Privacidade

O servidor escuta só em `127.0.0.1:17700`. Sem rede externa, sem CDN, sem telemetria; seus números nunca saem desta máquina.

## Limites honestos

Tempos manuais de split podem divergir do tempo do jogo; siga sempre as regras de cronometragem e verificação da sua comunidade.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
