# Image to TIFF Converter

![Proteus the shape-changing sea god, beside a pixel-art stack of images](.github/banner.webp)

A simple cross-platform CLI tool to convert PNG and JPEG images to TIFF format without quality loss.

## Features

- ✅ Converts PNG and JPEG to TIFF
- ✅ Lossless conversion (no compression)
- ✅ Batch processing
- ✅ Preserves transparency (PNG with alpha channel)
- ✅ Preserves color profiles
- ✅ Optional recursive folder processing
- ✅ Cross-platform (Windows, macOS, Linux)

## Installation

### Prerequisites
- Python 3.11 or higher (Pillow 13 needs it)

### Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

Or install Pillow directly:
```bash
pip install Pillow
```

## Usage

### Basic Usage

Convert all images from input folder to output folder:
```bash
python image_to_tiff.py -i ./input -o ./output
```

### Recursive Mode

Process all images including subfolders (preserves folder structure):
```bash
python image_to_tiff.py -i ./input -o ./output -r
```

### Examples

**Windows:**
```cmd
python image_to_tiff.py -i C:\Users\YourName\Pictures -o C:\Users\YourName\TIFF
```

**macOS/Linux:**
```bash
python image_to_tiff.py -i ~/Pictures -o ~/TIFF
```

**Current directory:**
```bash
python image_to_tiff.py -i . -o ./tiff_output
```

## Command Line Options

```
-i, --input     Input folder containing PNG/JPEG images (required)
-o, --output    Output folder for TIFF files (required)
-r, --recursive Process subfolders recursively (optional)
-h, --help      Show help message
```

## Technical Details

### Quality Preservation

- **PNG → TIFF**: 100% lossless conversion. PNG is already lossless, and TIFF preserves all data including transparency.
- **JPEG → TIFF**: Preserves the quality of the JPEG. Since JPEG is lossy, the TIFF will contain the same quality as the original JPEG (cannot recover lost data).

### TIFF Settings

- **Compression**: None (uncompressed for maximum quality)
- **Color Mode**: Preserved from original (RGB, RGBA, Grayscale, etc.)
- **Transparency**: Preserved for PNG files with alpha channel
- **Metadata**: Basic metadata preserved

### File Naming

Output files will have the same base name as input files with `.tiff` extension:
- `photo.png` → `photo.tiff`
- `image.jpg` → `image.tiff`

## Supported Formats

### Input
- PNG (.png)
- JPEG (.jpg, .jpeg)

### Output
- TIFF (.tiff)

## Troubleshooting

### "No module named 'PIL'"
Install Pillow:
```bash
pip install Pillow
```

### "Permission denied"
Make sure you have write permissions for the output folder.

### "No images found"
Check that:
- Input folder path is correct
- Files have `.png`, `.jpg`, or `.jpeg` extensions
- Use `-r` flag if images are in subfolders

## Making it Executable (Optional)

### macOS/Linux:
```bash
chmod +x image_to_tiff.py
./image_to_tiff.py -i ./input -o ./output
```

### Add to PATH (All Platforms):
Move the script to a folder in your PATH to run it from anywhere.

## Notes

- Output folder is created automatically if it doesn't exist
- Existing files with the same name will be overwritten
- Original files are never modified
- TIFF files are typically larger than PNG/JPEG due to no compression

## License

MIT. Use it, fork it, sell it. See `LICENSE`.
