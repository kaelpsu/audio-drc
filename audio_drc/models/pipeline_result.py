from dataclasses import dataclass

from .loudness_analysis import LoudnessAnalysis
from .rms_statistics import RMSStatistics
from .compressor_settings import CompressorSettings


@dataclass
class PipelineResult:
    loudness: LoudnessAnalysis
    statistics: RMSStatistics
    compressor: CompressorSettings
    filters: list[str]
    command: list[str]