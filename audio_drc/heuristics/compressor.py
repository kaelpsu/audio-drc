from audio_drc.models import RMSStatistics
from audio_drc.models import CompressorSettings


class CompressorHeuristic:

    def choose(
        self,
        lra: float,
        stats: RMSStatistics,
    ) -> CompressorSettings:
        
        threshold = stats.p75

        if lra < 10:
            ratio = 1.5 
        elif lra < 15:
            ratio = 2.0
        elif lra < 20:
            ratio = 3.0
        elif lra < 25:
            ratio = 4.0 
        else:
            ratio = 5.0

        return CompressorSettings(
            threshold=threshold,
            ratio=ratio,
            attack=20,
            release=250,
        )