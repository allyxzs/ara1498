# ARA 1498 · Search for Life Lab

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1498 Search for Life Lab demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1498 logo" width="96" align="left">

**A spectrum fingerprint lab: weigh biosignature evidence with a sceptical prior and named false positives.**

ARA 1498 scores search-for-life evidence for a target you describe — detected gases with SNR and repeat counts, context (liquid water, habitable zone, rocky planet, how far abiotic explanations have been ruled out) and false-positive risks. A transparent log10-odds model adds each named contribution, rewards chemical disequilibrium pairs such as O2+CH4, subtracts abiotic channels, and returns a posterior probability with a cautious verdict. The page lets you toggle gases on a spectrum fingerprint and watch the probability move. Local only, Python standard library, zero dependencies.

<br clear="left">

![Web interface](assets/print.png)

## What it does

- **Log10-odds evidence model** — sceptical 1% prior, per-gas weights scaled by SNR and repeats, every contribution listed by name.
- **Disequilibrium bonus** — O2+CH4 (and O3+CH4, N2O+O2) count for more than the sum of parts.
- **False positives subtract** — abiotic oxygen, volcanic methane, stellar contamination, instrumental artefacts and photochemistry mimics.
- **Honest verdict cap** — without abiotic channels mostly ruled out, the verdict never exceeds “strong candidate”, however pretty the spectrum.
- **Trilingual spectrum UI** — complete EN/PT/ES page, English by default, preference saved; READMEs in the three languages.

## Example (deterministic demo)

```text
ARA 1498 Search for Life Lab - demo (fictional targets, 2026-12-18)
Hycean Demo b (fictional)    P=0.206  log10-odds -0.59  intriguing
Earth-twin Demo (fictional)  P=0.998  log10-odds +2.68  extraordinary-verify-independently
Acid-cloud Demo (fictional)  P=0.004  log10-odds -2.37  no-credible-signal
strongest: Earth-twin Demo (fictional) (P=0.998)
note: a probability is not a discovery - abiotic channels must be excluded first.
```

## Chart

![Generated chart](assets/grafico.svg)

## How to run

```sh
./bin/ara1498 demo
./bin/ara1498 assess exemplo/evidencias.json
./bin/ara1498 grafico assets/grafico.svg
./bin/ara1498 serve   # http://127.0.0.1:14980
```

Requires Python 3.10+. No install step, no dependencies.

## Local JSON API

| Route | Description |
|---|---|
| `GET /` | Trilingual spectrum page |
| `GET /api/health` | Health check |
| `GET /api/demo` | Three demo cases as JSON |
| `POST /api/assess` | Assess one case (see exemplo/evidencias.json) |

## Tests

```sh
make check   # tests + deterministic chart diff + demo + example
```

Covers the odds model, disequilibrium bonus, false-positive subtraction and verdict cap, validation, deterministic demo/chart, the three i18n dictionaries (identical keys), README cross-links and the HTTP API.

## Privacy

Everything runs on your machine. The server binds only to `127.0.0.1`, there is no account, no telemetry, no CDN and no external network call. Your inputs never leave the computer.

## Honest limits

This is a **teaching model, not a detection instrument**: weights are illustrative, the prior is a choice, and a high posterior probability is **not a discovery of life**. Real biosignature claims require abiotic channels to be modelled and excluded, repeated observations and independent replication by other teams and instruments.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
