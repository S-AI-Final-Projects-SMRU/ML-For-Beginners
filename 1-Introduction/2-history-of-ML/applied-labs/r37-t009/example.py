from dataclasses import dataclass

REQUIRED_FIELDS = ("asset", "threat", "control", "residual_risk")

@dataclass(frozen=True)
class SecurityScenario:
    scenario_id: str
    era: str
    asset: str
    threat: str
    control: str
    residual_risk: str

@dataclass(frozen=True)
class RubricVerdict:
    scenario_id: str
    status: str
    reasons: tuple
    alignment_score: float

HISTORICAL_ML_SCENARIOS = (
    SecurityScenario(
        "hist-1958-perceptron",
        "1950s Perceptron Era",
        "Perceptron potentiometer weight matrix and punch-card deck",
        "Unauthorized weight tampering or punch-card substitution",
        "Cabinet lock and punch-card checksum verification",
        "Manual calibration drift by authorized operators",
    ),
    SecurityScenario(
        "hist-1986-backprop",
        "1980s Backpropagation Era",
        "Shared multi-layer perceptron training tape corpus",
        "Poisoned training samples injected into magnetic tape",
        "Digest validation before tape ingestion and holdout checks",
        "Subtle label-flip poisoning below drift threshold",
    ),
    SecurityScenario(
        "hist-2010s-benchmark",
        "2010s Cloud Benchmark Era",
        "Public image benchmark mirror and leaderboard API",
        "Leaderboard API query probing to infer private labels",
        "Rate-limited API queries and split quarantine",
        "Multi-account slow probing of aggregate scores",
    ),
)

def _tokens(text: str) -> set:
    clean = "".join(c.lower() if c.isalnum() else " " for c in text)
    stop = {"with", "from", "that", "this", "into", "before", "checks"}
    return {w for w in clean.split() if len(w) >= 3 and w not in stop}

def evaluate_scenario(sc: SecurityScenario, min_overlap: int = 1) -> RubricVerdict:
    missing = [f for f in REQUIRED_FIELDS if not getattr(sc, f, "").strip()]
    if missing:
        return RubricVerdict(sc.scenario_id, "FAIL", tuple(f"Missing {f}" for f in missing), 0.0)
    t_tok, c_tok = _tokens(sc.threat), _tokens(sc.control)
    overlap, union = t_tok & c_tok, t_tok | c_tok
    score = round(len(overlap) / len(union), 4) if union else 0.0
    if len(overlap) < min_overlap:
        return RubricVerdict(sc.scenario_id, "REVIEW", ("Control unrelated to threat",), score)
    return RubricVerdict(sc.scenario_id, "PASS", ("Valid and aligned",), score)

def run_controlled_experiment() -> list:
    s0, s1, s2 = HISTORICAL_ML_SCENARIOS
    batch = [
        (s0, "PASS"), (s1, "PASS"), (s2, "PASS"),
        (SecurityScenario("p1", s0.era, s0.asset, s0.threat, "Breakroom coffee timer", s0.residual_risk), "REVIEW"),
        (SecurityScenario("p2", s1.era, s1.asset, s1.threat, "Office chair height policy", s1.residual_risk), "REVIEW"),
        (SecurityScenario("p3", s2.era, s2.asset, "API query probing", "Throttling external API requests", s2.residual_risk), "PASS"),
    ]
    configs = [("small_n2", 2, 1), ("medium_n4", 4, 1), ("strict_n6", 6, 2)]
    out = []
    for name, n, ov in configs:
        sub = batch[:n]
        ok = sum(1 for item, exp in sub if evaluate_scenario(item, ov).status == exp)
        out.append({"config": name, "n": n, "min_overlap": ov, "agreement_rate": round(ok / n, 4)})
    return out

if __name__ == "__main__":
    for s in HISTORICAL_ML_SCENARIOS:
        print(s.scenario_id, evaluate_scenario(s))
    for r in run_controlled_experiment():
        print(r)
