import re
import subprocess


class RMSAnalyzer:

    def analyze(self, input_file: str, window: float) -> list[float]:
        
        print("Running FFmpeg RMS analysis...")

        cmd = [
            "ffmpeg",
            "-i", input_file,
            "-af",
            f"astats=metadata=1:length={window},ametadata=print:file=-",
            "-f",
            "null",
            "-"
        ]

        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        matches = re.findall(
            r"RMS_level=([-0-9a-zA-Z.]+)",
            result.stdout
        )

        return [float(x) for x in matches]