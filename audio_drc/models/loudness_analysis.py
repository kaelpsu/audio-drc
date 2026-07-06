from dataclasses import dataclass


@dataclass
class LoudnessAnalysis:
    input_i: float
    input_tp: float
    input_lra: float
    input_thresh: float

    output_i: float
    output_tp: float
    output_lra: float
    output_thresh: float

    normalization_type: str
    target_offset: float