from audio_drc.models import RMSStatistics
import numpy as np

class StatisticsAnalyzer:

    def analyze(self, rms_values: list[float]) -> RMSStatistics:

        print("Running statistical analysis on RMS values...")

        # Remove -inf (silence) values from the RMS values
        values = np.array(
            [v for v in rms_values if np.isfinite(v)]
        )

        return RMSStatistics(
            minimum=np.min(values),
            maximum=np.max(values),
            mean=np.mean(values),
            median=np.median(values),

            p10=np.percentile(values, 10),
            p25=np.percentile(values, 25),
            p50=np.percentile(values, 50),
            p75=np.percentile(values, 75),
            p90=np.percentile(values, 90),
            p95=np.percentile(values, 95),
        )