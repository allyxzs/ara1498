# ARA 1498 · Search for Life Lab

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![ARA 1498 Search for Life Lab demostración](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1498 logo" width="96" align="left">

**Un laboratorio de huella espectral: pondera la evidencia de biofirmas con un prior escéptico y falsos positivos con nombre.**

ARA 1498 puntúa la evidencia de búsqueda de vida de un objetivo que describes: gases detectados con SNR y repeticiones, contexto (agua líquida, zona habitable, planeta rocoso, cuánto se han descartado las explicaciones abióticas) y riesgos de falso positivo. Un modelo transparente de log10 de probabilidades suma cada contribución con nombre, recompensa pares en desequilibrio químico como O2+CH4, resta canales abióticos y devuelve una probabilidad posterior con veredicto cauteloso. En la página, activa gases en una huella dactilar de espectro y observa cómo se mueve la probabilidad. Solo local, biblioteca estándar de Python, cero dependencias.

<br clear="left">

![Interfaz web](assets/print.png)

## Qué hace

- **Modelo de evidencia en log10** — prior escéptico del 1 %, pesos por gas escalados por SNR y repeticiones, cada contribución listada por su nombre.
- **Bonus de desequilibrio** — O2+CH4 (y O3+CH4, N2O+O2) valen más que la suma de las partes.
- **Los falsos positivos restan** — oxígeno abiótico, metano volcánico, contaminación estelar, artefactos instrumentales y imitaciones fotoquímicas.
- **Techo honesto de veredicto** — sin descartar la mayoría de canales abióticos, el veredicto nunca supera «candidato fuerte», por bonito que sea el espectro.
- **UI de espectro trilingüe** — página completa EN/PT/ES, inglés por defecto, preferencia guardada; README en los tres idiomas.

## Ejemplo (demo determinista)

```text
ARA 1498 Search for Life Lab - demo (fictional targets, 2026-12-18)
Hycean Demo b (fictional)    P=0.206  log10-odds -0.59  intriguing
Earth-twin Demo (fictional)  P=0.998  log10-odds +2.68  extraordinary-verify-independently
Acid-cloud Demo (fictional)  P=0.004  log10-odds -2.37  no-credible-signal
strongest: Earth-twin Demo (fictional) (P=0.998)
note: a probability is not a discovery - abiotic channels must be excluded first.
```

## Gráfico

![Gráfico generado](assets/grafico.svg)

## Cómo ejecutar

```sh
./bin/ara1498 demo
./bin/ara1498 assess exemplo/evidencias.json
./bin/ara1498 grafico assets/grafico.svg
./bin/ara1498 serve   # http://127.0.0.1:14980
```

Requiere Python 3.10+. Sin instalación ni dependencias.

## API JSON local

| Route | Descripción |
|---|---|
| `GET /` | Página trilingüe del espectro |
| `GET /api/health` | Comprobación de salud |
| `GET /api/demo` | Tres casos demo en JSON |
| `POST /api/assess` | Evaluar un caso (consulta exemplo/evidencias.json) |

## Pruebas

```sh
make check   # tests + deterministic chart diff + demo + example
```

Cubre el modelo de probabilidades, bonus de desequilibrio, resta de falsos positivos y techo de veredicto, validación, demo/gráfico deterministas, los tres diccionarios i18n (claves idénticas), enlaces entre README y la API HTTP.

## Privacidad

Todo se ejecuta en tu máquina. El servidor escucha solo en `127.0.0.1`, sin cuenta, sin telemetría, sin CDN y sin llamadas de red externa. Tus datos nunca salen del ordenador.

## Límites honestos

Esto es un **modelo didáctico, no un instrumento de detección**: los pesos son ilustrativos, el prior es una elección y una probabilidad posterior alta **no es un descubrimiento de vida**. Las afirmaciones reales de biofirmas exigen canales abióticos modelados y excluidos, observaciones repetidas y replicación independiente por otros equipos e instrumentos.

## Licencia

MIT © 2026 allyxzs. Consulta [LICENSE](LICENSE).
