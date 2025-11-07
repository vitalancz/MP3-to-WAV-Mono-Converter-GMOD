# MP3 to WAV (Mono) Converter (GMOD)

A Python utility for batch converting `.mp3` files into mono `.wav` files perfect for gmod.  
Designed for audio preprocessing, dataset preparation, or standardizing audio files for ML/ASR pipelines.

---

## Features

- Batch conversion of `.mp3` files in a folder
- Mono, 16-bit PCM output format
- Optional resampling to a target sample rate (e.g., 16kHz for speech recognition)
- Recursive mode to preserve subfolder structures
- Overwrite control for existing files
- Dependency auto-install (`pydub`, `imageio-ffmpeg`)
- Uses system `ffmpeg` if available, otherwise falls back to a managed binary

---

## Installation

Clone this repository:

```bash
git clone https://github.com/yourusername/mp3-to-wav-mono.git
cd mp3-to-wav-mono
```

Install dependencies (the script can also auto-install them if missing):

```bash
pip install -r requirements.txt
```

Make sure you have **ffmpeg** installed:
- macOS: `brew install ffmpeg`
- Ubuntu/Debian: `sudo apt-get install ffmpeg`
- Windows: [Download here](https://ffmpeg.org/download.html)

---

## Requirements

Here is the complete `requirements.txt` content (can be placed in the same repository):

```
pydub
imageio-ffmpeg
```

---

## Usage

### Basic
```bash
python mp3_to_wav_mono.py
```
Converts files from `./INPUT` → `./OUTPUT`.

### Custom Input/Output
```bash
python mp3_to_wav_mono.py --input ./songs --output ./converted
```

### Recursive Subfolders
```bash
python mp3_to_wav_mono.py --input ./library --output ./processed --recursive
```

### Resample to 16 kHz
```bash
python mp3_to_wav_mono.py --input ./audio --output ./wav --sample-rate 16000
```

### Overwrite Existing Files
```bash
python mp3_to_wav_mono.py --overwrite
```

### Verbose Logging
```bash
python mp3_to_wav_mono.py --verbose
```

---

## Command-Line Arguments

| Argument          | Short | Default   | Description |
|-------------------|-------|-----------|-------------|
| `--input`         | `-i`  | `./INPUT` | Input folder containing `.mp3` files |
| `--output`        | `-o`  | `./OUTPUT`| Output folder for converted `.wav` files |
| `--recursive`     | `-r`  | `False`   | Process subdirectories recursively |
| `--sample-rate`   | `-sr` | None      | Target sample rate (Hz). If omitted, original is kept |
| `--overwrite`     |       | `False`   | Overwrite existing `.wav` files |
| `--verbose`       | `-v`  | `False`   | Enable detailed debug logging |

---

## Example Workflow

1. Place your `.mp3` files into an `INPUT` folder.
2. Run the script:
   ```bash
   python mp3_to_wav_mono.py --recursive --sample-rate 16000
   ```
3. Find converted `.wav` files in the `OUTPUT` folder.

---

## Library Integration

You can also import and use the conversion function directly in Python:

```python
from pathlib import Path
from mp3_to_wav_mono import convert_mp3_to_wav_mono

convert_mp3_to_wav_mono(Path("song.mp3"), Path("song.wav"), sample_rate=16000)
```

---

## .gitignore

A suggested `.gitignore` file for this project:

```
__pycache__/
*.pyc
*.pyo
*.pyd
*.swp
*.swo
.env
.venv
ENV/
env/
venv/
INPUT/
OUTPUT/
```

---

## Acknowledgments

- [pydub](https://github.com/jiaaro/pydub) – Audio manipulation library  
- [imageio-ffmpeg](https://pypi.org/project/imageio-ffmpeg/) – Managed FFmpeg binaries  
- [FFmpeg](https://ffmpeg.org/) – Multimedia framework


## Support Discord
- [Click Me!](https://discord.gg/mvJUbJSQAq)
