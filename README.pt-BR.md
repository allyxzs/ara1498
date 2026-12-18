# ARA 1498 · Search for Life Lab

[English](README.md) · **Português** · [Español](README.es.md)

![ARA 1498 Search for Life Lab demonstração](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1498 logo" width="96" align="left">

**Um laboratório de impressão digital espectral: pese evidências de biossinaturas com prior cético e falsos positivos nomeados.**

O ARA 1498 pontua evidências de busca por vida de um alvo que você descreve — gases detectados com SNR e repetições, contexto (água líquida, zona habitável, planeta rochoso, quanto das explicações abióticas já foi descartado) e riscos de falso positivo. Um modelo transparente de log10 das chances soma cada contribuição nomeada, recompensa pares em desequilíbrio químico como O2+CH4, subtrai canais abióticos e devolve uma probabilidade posterior com veredito cauteloso. Na página, alterne gases numa impressão digital de espectro e veja a probabilidade se mover. Só local, biblioteca padrão do Python, zero dependências.

<br clear="left">

![Interface web](assets/print.png)

## O que faz

- **Modelo de evidências em log10** — prior cético de 1%, pesos por gás escalados por SNR e repetições, cada contribuição listada pelo nome.
- **Bônus de desequilíbrio** — O2+CH4 (e O3+CH4, N2O+O2) valem mais que a soma das partes.
- **Falsos positivos subtraem** — oxigênio abiótico, metano vulcânico, contaminação estelar, artefatos instrumentais e mímicas fotoquímicas.
- **Teto honesto de veredito** — sem descartar a maior parte dos canais abióticos, o veredito nunca passa de “candidato forte”, por mais bonito o espectro.
- **UI de espectro trilíngue** — página completa EN/PT/ES, inglês padrão, preferência salva; READMEs nos três idiomas.

## Exemplo (demo determinística)

```text
ARA 1498 Search for Life Lab - demo (fictional targets, 2026-12-18)
Hycean Demo b (fictional)    P=0.206  log10-odds -0.59  intriguing
Earth-twin Demo (fictional)  P=0.998  log10-odds +2.68  extraordinary-verify-independently
Acid-cloud Demo (fictional)  P=0.004  log10-odds -2.37  no-credible-signal
strongest: Earth-twin Demo (fictional) (P=0.998)
note: a probability is not a discovery - abiotic channels must be excluded first.
```

## Gráfico

![Gráfico gerado](assets/grafico.svg)

## Como rodar

```sh
./bin/ara1498 demo
./bin/ara1498 assess exemplo/evidencias.json
./bin/ara1498 grafico assets/grafico.svg
./bin/ara1498 serve   # http://127.0.0.1:14980
```

Requer Python 3.10+. Sem instalação, sem dependências.

## API JSON local

| Route | Descrição |
|---|---|
| `GET /` | Página trilíngue do espectro |
| `GET /api/health` | Verificação de saúde |
| `GET /api/demo` | Três casos da demo em JSON |
| `POST /api/assess` | Avaliar um caso (veja exemplo/evidencias.json) |

## Testes

```sh
make check   # tests + deterministic chart diff + demo + example
```

Cobre o modelo de chances, bônus de desequilíbrio, subtração de falsos positivos e teto de veredito, validação, demo/gráfico determinísticos, os três dicionários i18n (chaves idênticas), links entre READMEs e a API HTTP.

## Privacidade

Tudo roda na sua máquina. O servidor escuta só em `127.0.0.1`, sem conta, sem telemetria, sem CDN e sem chamadas de rede externa. Seus dados nunca saem do computador.

## Limites honestos

Isto é um **modelo didático, não um instrumento de detecção**: os pesos são ilustrativos, o prior é uma escolha, e probabilidade posterior alta **não é descoberta de vida**. Alegações reais de biossinatura exigem canais abióticos modelados e excluídos, observações repetidas e replicação independente por outras equipes e instrumentos.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
