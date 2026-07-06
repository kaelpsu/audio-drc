import subprocess


class FFmpegRunner:

    def run(self, command: list[str]) -> None:

        subprocess.run(
            command,
            check=True
        )