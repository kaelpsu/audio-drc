import json
import re
import subprocess

from audio_drc.models import LoudnessAnalysis

class LoudnessAnalyzer:

    def analyze(self, input_file: str) -> LoudnessAnalysis:

        print("Running FFmpeg loudness analysis...")

        cmd = [
            "ffmpeg",
            "-i", input_file,
            "-af", "loudnorm=print_format=json",
            "-f", "null",
            "-"
        ]

        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        match = re.search(r"\{[\s\S]*?\}", result.stderr)

        if match is None:
            raise RuntimeError("Failed to parse FFmpeg output for loudness analysis.")

        data = json.loads(match.group())

        return LoudnessAnalysis(
            input_i=float(data["input_i"]),
            input_tp=float(data["input_tp"]),
            input_lra=float(data["input_lra"]),
            input_thresh=float(data["input_thresh"]),

            output_i=float(data["output_i"]),
            output_tp=float(data["output_tp"]),
            output_lra=float(data["output_lra"]),
            output_thresh=float(data["output_thresh"]),

            normalization_type=data["normalization_type"],
            target_offset=float(data["target_offset"])
        )