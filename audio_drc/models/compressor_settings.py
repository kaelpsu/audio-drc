from dataclasses import dataclass


@dataclass
class CompressorSettings:
    threshold: float
    ratio: float
    attack: float
    release: float