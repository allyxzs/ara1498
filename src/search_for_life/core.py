"""ARA 1498 Search for Life Lab - testable core (no I/O).

Weighs biosignature evidence with a transparent log10-odds model: each gas
detection, chemical disequilibrium pair and context factor adds or subtracts
a named amount, false-positive channels subtract, and the result is a
posterior probability plus a cautious verdict. It never claims "life found":
extraordinary claims stay capped until abiotic explanations are excluded.
"""
import math

# Base log10-odds contribution of a confident detection of each gas.
GAS_WEIGHTS = {
    "O2": 0.9, "O3": 0.7, "CH4": 0.5, "N2O": 0.8, "DMS": 0.6,
    "PH3": 0.35, "H2O": 0.3, "CO2": 0.1, "NH3": 0.3, "CH3Cl": 0.55,
}
# Pairs in chemical disequilibrium are worth more than the sum of parts.
PAIRS = {("CH4", "O2"): 0.9, ("CH4", "O3"): 0.7, ("N2O", "O2"): 0.4}
PRIOR_LOG10_ODDS = -2.0  # sceptical prior: 1% before evidence


def _check(cond, msg):
    if not cond:
        raise ValueError(msg)


def assess(case):
    """Assess one target. Returns dict with contributions and verdict."""
    _check(isinstance(case, dict), "case must be an object")
    target = case.get("target")
    _check(isinstance(target, str) and target.strip(), "case.target is required")
    obs = case.get("observations") or []
    _check(isinstance(obs, list) and obs, "case.observations must be a non-empty list")
    ctx = case.get("context") or {}
    risks = case.get("false_positives") or {}

    contributions = [{"factor": "prior", "log10_odds": PRIOR_LOG10_ODDS}]
    detected = {}
    for o in obs:
        gas = str(o.get("gas", "")).upper()
        _check(gas in GAS_WEIGHTS, f"unknown gas: {gas or '(empty)'}")
        snr = float(o.get("snr", 3))
        repeats = int(o.get("repeats", 1))
        _check(snr > 0, f"snr must be > 0 ({gas})")
        _check(repeats >= 1, f"repeats must be >= 1 ({gas})")
        # Confidence scales with SNR (saturating at 8) and repeat observations.
        conf = min(1.0, snr / 8.0) * (0.7 + 0.3 * min(1.0, (repeats - 1) / 2.0))
        value = round(GAS_WEIGHTS[gas] * conf, 3)
        contributions.append({"factor": f"gas:{gas}", "log10_odds": value,
                              "snr": snr, "repeats": repeats})
        detected[gas] = max(detected.get(gas, 0.0), conf)

    for (a, b), bonus in PAIRS.items():
        if a in detected and b in detected:
            contributions.append({
                "factor": f"disequilibrium:{a}+{b}",
                "log10_odds": round(bonus * min(detected[a], detected[b]), 3)})

    if ctx.get("liquid_water_evidence"):
        contributions.append({"factor": "context:liquid-water", "log10_odds": 0.4})
    if ctx.get("habitable_zone"):
        contributions.append({"factor": "context:habitable-zone", "log10_odds": 0.25})
    if ctx.get("rocky_planet"):
        contributions.append({"factor": "context:rocky-planet", "log10_odds": 0.15})
    ruled_out = float(ctx.get("abiotic_ruled_out", 0.0))
    _check(0.0 <= ruled_out <= 1.0, "context.abiotic_ruled_out must be 0..1")
    if ruled_out:
        contributions.append({"factor": "abiotic-explanations-ruled-out",
                              "log10_odds": round(0.8 * ruled_out, 3)})

    risk_weights = {"abiotic_oxygen": -0.8, "volcanic_methane": -0.5,
                    "stellar_contamination": -0.6, "instrumental_artefact": -0.7,
                    "photochemistry_mimic": -0.55}
    active_risks = []
    for name, weight in risk_weights.items():
        level = float(risks.get(name, 0.0))
        _check(0.0 <= level <= 1.0, f"false_positives.{name} must be 0..1")
        if level:
            contributions.append({"factor": f"false-positive:{name}",
                                  "log10_odds": round(weight * level, 3)})
            if level >= 0.5:
                active_risks.append(name)

    log_odds = round(sum(c["log10_odds"] for c in contributions), 3)
    odds = 10 ** log_odds
    probability = odds / (1.0 + odds)
    # Honest cap: without mostly ruling out abiotic channels, never exceed
    # "strong candidate", however pretty the spectrum looks.
    if probability < 0.05:
        verdict = "no-credible-signal"
    elif probability < 0.3:
        verdict = "intriguing"
    elif probability < 0.7 or ruled_out < 0.8:
        verdict = "strong-candidate"
    elif probability < 0.95:
        verdict = "compelling"
    else:
        verdict = "extraordinary-verify-independently"

    next_steps = []
    if any(int(o.get("repeats", 1)) < 2 for o in obs):
        next_steps.append("repeat-observations")
    if ruled_out < 0.8:
        next_steps.append("model-abiotic-channels")
    if active_risks:
        next_steps.append("address-false-positives:" + ",".join(active_risks))
    if "H2O" not in detected:
        next_steps.append("search-for-water-vapour")
    next_steps.append("independent-team-replication")

    contributions.sort(key=lambda c: -abs(c["log10_odds"]))
    return {
        "target": target,
        "log10_odds": log_odds,
        "probability": round(probability, 4),
        "verdict": verdict,
        "gases_detected": sorted(detected),
        "contributions": contributions,
        "next_steps": next_steps,
    }


DEMO_CASES = [
    {"target": "Hycean Demo b (fictional)",
     "observations": [{"gas": "DMS", "snr": 4.2, "repeats": 2},
                      {"gas": "CH4", "snr": 6.0, "repeats": 3},
                      {"gas": "CO2", "snr": 7.0, "repeats": 3},
                      {"gas": "H2O", "snr": 3.5, "repeats": 2}],
     "context": {"liquid_water_evidence": True, "habitable_zone": True,
                 "rocky_planet": False, "abiotic_ruled_out": 0.4},
     "false_positives": {"photochemistry_mimic": 0.4, "stellar_contamination": 0.3}},
    {"target": "Earth-twin Demo (fictional)",
     "observations": [{"gas": "O2", "snr": 9.0, "repeats": 4},
                      {"gas": "CH4", "snr": 8.0, "repeats": 4},
                      {"gas": "H2O", "snr": 9.0, "repeats": 4},
                      {"gas": "N2O", "snr": 5.0, "repeats": 2}],
     "context": {"liquid_water_evidence": True, "habitable_zone": True,
                 "rocky_planet": True, "abiotic_ruled_out": 0.9},
     "false_positives": {"abiotic_oxygen": 0.1}},
    {"target": "Acid-cloud Demo (fictional)",
     "observations": [{"gas": "PH3", "snr": 3.1, "repeats": 1}],
     "context": {"liquid_water_evidence": False, "habitable_zone": False,
                 "rocky_planet": True, "abiotic_ruled_out": 0.1},
     "false_positives": {"instrumental_artefact": 0.6, "photochemistry_mimic": 0.5}},
]


def demo():
    results = [assess(c) for c in DEMO_CASES]
    best = max(results, key=lambda r: r["probability"])
    return {"cases": results,
            "summary": {"count": len(results), "strongest": best["target"],
                        "strongest_probability": best["probability"]}}


def format_demo(d):
    lines = ["ARA 1498 Search for Life Lab - demo (fictional targets, 2026-12-18)"]
    for r in d["cases"]:
        lines.append(f"{r['target']:<28} P={r['probability']:.3f}  log10-odds {r['log10_odds']:+.2f}  {r['verdict']}")
    lines.append(f"strongest: {d['summary']['strongest']} (P={d['summary']['strongest_probability']:.3f})")
    lines.append("note: a probability is not a discovery - abiotic channels must be excluded first.")
    return "\n".join(lines) + "\n"


def grafico_svg():
    """Deterministic SVG: contribution waterfall for the Earth-twin demo."""
    r = assess(DEMO_CASES[1])
    items = [c for c in r["contributions"] if c["factor"] != "prior"]
    items.sort(key=lambda c: c["log10_odds"])
    width, row_h, top, mid = 900, 40, 70, 470
    height = top + len(items) * row_h + 60
    scale = 300.0
    body = []
    for i, c in enumerate(items):
        y = top + i * row_h
        v = c["log10_odds"]
        x0 = mid if v >= 0 else mid + v * scale
        w = max(4.0, abs(v) * scale)
        color = "#4ade80" if v >= 0 else "#f87171"
        body.append(f'<text x="{mid - 14}" y="{y + 20}" text-anchor="end" fill="#dcfce7" '
                    f'font-size="15" font-family="sans-serif">{c["factor"]}</text>')
        body.append(f'<rect x="{x0:.1f}" y="{y}" width="{w:.1f}" height="26" rx="6" fill="{color}"/>')
        body.append(f'<text x="{mid + v * scale + (10 if v >= 0 else -10):.1f}" y="{y + 19}" '
                    f'text-anchor="{"start" if v >= 0 else "end"}" fill="#f0fdf4" font-size="15" '
                    f'font-family="sans-serif">{v:+.2f}</text>')
    return ("<svg xmlns=\"http://www.w3.org/2000/svg\" "
            f'viewBox="0 0 {width} {height}" role="img" aria-label="Biosignature evidence chart">'
            f'<rect width="{width}" height="{height}" fill="#04150a"/>'
            f'<text x="40" y="40" fill="#f0fdf4" font-size="22" font-weight="bold" '
            f'font-family="sans-serif">Evidence waterfall - Earth-twin Demo (log10 odds)</text>'
            f'<line x1="{mid}" y1="{top - 12}" x2="{mid}" y2="{height - 44}" stroke="#166534" stroke-width="2"/>'
            + "".join(body) + "</svg>\n")
