from dataclasses import dataclass

@dataclass
class RMSStatistics:
    minimum: float
    maximum: float
    mean: float
    median: float

    p10: float
    p25: float
    p50: float
    p75: float
    p90: float
    p95: float