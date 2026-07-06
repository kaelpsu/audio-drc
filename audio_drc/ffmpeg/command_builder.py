class FFmpegCommandBuilder:

    def build(
        self,
        input_file: str,
        output_file: str,
        filters: list[str],
    ) -> list[str]:

        return [
            "ffmpeg",
            "-i", input_file,
            "-map", "0:v",
            "-map", "0:a:0",
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", "320k",
            "-ac", "2",
            "-af", ",".join(filters),
            output_file
        ]