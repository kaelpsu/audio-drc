from audio_drc.analysis import RMSAnalyzer
from audio_drc.analysis import StatisticsAnalyzer

from audio_drc.analysis import Plotter
from audio_drc.ffmpeg import LoudnessAnalyzer
from audio_drc.ffmpeg.command_builder import FFmpegCommandBuilder
from audio_drc.ffmpeg.filters import FilterBuilder

from audio_drc.ffmpeg.runner import FFmpegRunner
from audio_drc.heuristics import CompressorHeuristic
from audio_drc.models.pipeline_result import PipelineResult

from time import perf_counter

class AudioPipeline:

    def __init__(self):

        self.loudness = LoudnessAnalyzer()
        self.rms = RMSAnalyzer()
        self.statistics = StatisticsAnalyzer()

        self.heuristic = CompressorHeuristic()

        self.filters = FilterBuilder()
        self.commands = FFmpegCommandBuilder()

        self.runner = FFmpegRunner()

    def run(
        self,
        input_file: str,
        output_file: str,
        execute: bool = True,
        rms_window: float = 0.25
    )-> PipelineResult:
        
        t0 = perf_counter()
        loudness = self.loudness.analyze(input_file)
        print(f"Loudness analysis completed in {perf_counter() - t0:.2f} seconds.")

        if loudness.input_lra <= 18:
            answer = input(
                f"Warning: The input audio has a low LRA ({loudness.input_lra:.2f} LU).\n"
                "Applying compression may unnecessarily reduce its dynamic range.\n"
                "Do you want to continue? [y/N]: "
            ).strip().lower()

        if answer != "y":
            print("Operation cancelled.")
            exit(0)

        t0 = perf_counter()
        rms_values = self.rms.analyze(input_file, window=rms_window)
        print(f"RMS analysis completed in {perf_counter() - t0:.2f} seconds.")

        t0 = perf_counter()
        stats = self.statistics.analyze(rms_values)
        print(f"Statistical analysis completed in {perf_counter() - t0:.2f} seconds.")

        settings = self.heuristic.choose(loudness.input_lra, stats)

        filters = [self.filters.compressor(settings)]

        cmd = self.commands.build(input_file, output_file, filters)
        
        if execute:
            self.runner.run(cmd)

        Plotter.rms_histogram(rms_values, stats)
        
        return PipelineResult(
            loudness=loudness,
            statistics=stats,
            compressor=settings,
            filters=filters,
            command=cmd,
        )