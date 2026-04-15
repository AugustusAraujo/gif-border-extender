# GIF Border Extender

A Python utility to add a 300-pixel black border to GIF animations while preserving frame timing and animation properties.

## Overview

This tool processes GIF files frame-by-frame and adds a uniform black border around each frame, then reassembles them into an animated GIF. The original animation timing is maintained throughout the process.

## Features

- Adds 300-pixel black borders to GIF frames
- Preserves original animation duration and timing
- Converts frames to RGB for consistent color handling
- Processes both static images and animated GIFs

## Requirements

- Python 3.13+
- Pillow >= 12.2.0

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd gif-border-extender
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or with uv (if available):
```bash
uv pip install -r requirements.txt
```

## Usage

```python
from main import adquire_borda_preta_300px

# Add 300px black border to a GIF
adquire_borda_preta_300px('./download.gif', './output_borda_300px.gif')
```

### Parameters

- **arquivo_entrada** (str): Path to the input GIF file
- **arquivo_saida** (str): Path where the output GIF will be saved

## How It Works

1. Opens the input GIF file
2. Iterates through each frame in the animation
3. Converts each frame to RGB format (ensures color consistency)
4. Adds a 300-pixel black border using `ImageOps.expand()`
5. Saves all processed frames back as an animated GIF
6. Preserves the original frame duration for smooth playback

## Example

```bash
python main.py
```

This will process `./download.gif` and save the result to `./dsaida_borda_300px.gif`.

## Error Handling

The script includes basic error handling:
- Checks if frames were successfully processed
- Displays appropriate error messages if no frames are found

## Dependencies

- **Pillow (PIL)**: Image processing library for GIF manipulation

## License

[Add your license information here]
