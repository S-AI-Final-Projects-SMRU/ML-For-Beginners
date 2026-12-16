from dataclasses import dataclass

@dataclass(frozen=True)
class ClassificationScenario:
    scenario_id: str
    domain: str
    threshold: float
    probabilities: tuple
    labels: tuple
    notes: str = ""

@dataclass(frozen=True)
class ScenarioAssessment:
    scenario_id: str
    status: str
    tp: int
    fp: int
    tn: int
    fn: int
    accuracy: float
    precision: float
    recall: float

SAMPLE_SCENARIOS = (
    ClassificationScenario("balanced-05", "threshold-sweep", 0.5, (0.9, 0.8, 0.2, 0.1), (1, 1, 0, 0), "Clean separation"),
    ClassificationScenario("high-thresh-08", "threshold-sweep", 0.8, (0.9, 0.65, 0.2, 0.1), (1, 1, 0, 0), "Missed borderline positive"),
    ClassificationScenario("low-thresh-02", "threshold-sweep", 0.2, (0.9, 0.8, 0.35, 0.1), (1, 1, 0, 0), "Extra false positive"),
)

def assess_logistic_scenario(sc: ClassificationScenario) -> ScenarioAssessment:
    if not (0.0 <= sc.threshold <= 1.0):
        raise ValueError("threshold must be between 0.0 and 1.0")
    if len(sc.probabilities) != len(sc.labels) or not sc.labels:
        raise ValueError("probabilities and labels must be non-empty of equal length")
    for p, y in zip(sc.probabilities, sc.labels):
        if not (0.0 <= p <= 1.0):
            raise ValueError("probability must be between 0.0 and 1.0")
        if y not in (0, 1):
            raise ValueError("label must be 0 or 1")

    tp = fp = tn = fn = 0
    for p, y in zip(sc.probabilities, sc.labels):
        pred = 1 if p >= sc.threshold else 0
        if pred == 1 and y == 1:
            tp += 1
        elif pred == 1 and y == 0:
            fp += 1
        elif pred == 0 and y == 0:
            tn += 1
        else:
            fn += 1

    total = len(sc.labels)
    acc = round((tp + tn) / total, 4)
    prec = round(tp / (tp + fp), 4) if (tp + fp) else 0.0
    rec = round(tp / (tp + fn), 4) if (tp + fn) else 0.0
    return ScenarioAssessment(sc.scenario_id, "OK", tp, fp, tn, fn, acc, prec, rec)

def run_scenario_comparison() -> list:
    rows = []
    for sc in SAMPLE_SCENARIOS:
        res = assess_logistic_scenario(sc)
        rows.append({
            "scenario_id": res.scenario_id,
            "threshold": sc.threshold,
            "accuracy": res.accuracy,
            "precision": res.precision,
            "recall": res.recall,
        })
    return rows

if __name__ == "__main__":
    for r in run_scenario_comparison():
        print(r)
