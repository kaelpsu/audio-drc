import matplotlib.pyplot as plt
import numpy as np


class Plotter:

    @staticmethod
    def rms_histogram(rms_values: list[float], stats: dict[str, float]) -> None:

        values = np.array(
            [v for v in rms_values if np.isfinite(v)]
        )

        plt.figure(figsize=(10, 5))

        plt.hist(
            values,
            bins=40,
            edgecolor="black"
        )

        plt.axvline(stats.p10, color="r", linestyle="--", label="P10")
        plt.axvline(stats.p25, color="g", linestyle="--", label="P25")
        plt.axvline(stats.p50, color="b", linestyle="--", label="P50")
        plt.axvline(stats.p75, color="c", linestyle="--", label="P75")
        plt.axvline(stats.p90, color="m", linestyle="--", label="P90")
        plt.axvline(stats.p95, color="y", linestyle="--", label="P95")
        

        plt.xlabel("RMS (dBFS)")
        plt.ylabel("Número de janelas")
        plt.title("Distribuição dos níveis RMS")
        plt.legend()

        plt.grid(True, alpha=0.3)

        plt.show()