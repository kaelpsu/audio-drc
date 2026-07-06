# Audio DRC

Audio DRC is a Python project that automatically analyzes and reduces the dynamic range of movie audio tracks. The goal is to improve the listening experience on stereo devices by reducing the volume difference between dialogue and loud sound effects while preserving audio quality.

## Features

* Analyze audio loudness (LUFS, LRA)
* Automatic dynamic range detection
* Adaptive compressor parameter selection
* Stereo downmix for multichannel audio
* Audio processing powered by FFmpeg

## Installation

### Requirements

* Python 3.11+
* FFmpeg installed and available in your `PATH`

Clone the repository:

```bash
git clone https://github.com/kaelpsu/audio-drc.git
cd audio-drc
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the development dependencies:

```bash
pip install -r requirements.txt
```

Install the package in development mode:

```bash
pip install -e .
```

## Usage

```python
from audio_drc import AudioPipeline

pipeline = AudioPipeline()

pipeline.process(
    input_file="movie.mkv",
    output_file="movie_processed.mp4",
    execute=True,
    rms_window=0.25
)
```