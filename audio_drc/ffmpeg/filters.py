from audio_drc.models import CompressorSettings


class FilterBuilder:

    @staticmethod
    def compressor(settings: CompressorSettings) -> str:

        return (
            f"acompressor="
            f"threshold={settings.threshold}dB:"
            f"ratio={settings.ratio}:"
            f"attack={settings.attack}:"
            f"release={settings.release}"
        )