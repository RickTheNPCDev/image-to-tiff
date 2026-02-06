#!/usr/bin/env python3
"""
Image to TIFF Converter
Converts PNG and JPEG images to TIFF format without quality loss.
"""

import os
import sys
from pathlib import Path
from PIL import Image
import argparse


def convert_to_tiff(input_path, output_path):
    """
    Convert a single image to TIFF format.
    
    Args:
        input_path: Path to input image
        output_path: Path to output TIFF file
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        with Image.open(input_path) as img:
            # Preserve original color mode and metadata
            # For PNG: preserves transparency if present
            # For JPEG: preserves color profile
            
            # Convert RGBA to RGB if saving without alpha channel support
            if img.mode == 'RGBA':
                # Keep RGBA for TIFF (supports transparency)
                img.save(output_path, format='TIFF', compression='none')
            elif img.mode == 'P':
                # Convert palette images to RGB
                img = img.convert('RGB')
                img.save(output_path, format='TIFF', compression='none')
            else:
                # Save as-is for other modes
                img.save(output_path, format='TIFF', compression='none')
            
        return True
    except Exception as e:
        print(f"❌ Error converting {input_path.name}: {str(e)}")
        return False


def process_images(input_folder, output_folder, recursive=False):
    """
    Process all PNG and JPEG images in the input folder.
    
    Args:
        input_folder: Path to folder containing input images
        output_folder: Path to folder for output TIFF files
        recursive: Whether to process subfolders
    """
    input_path = Path(input_folder)
    output_path = Path(output_folder)
    
    # Validate input folder
    if not input_path.exists():
        print(f"❌ Input folder does not exist: {input_folder}")
        sys.exit(1)
    
    if not input_path.is_dir():
        print(f"❌ Input path is not a folder: {input_folder}")
        sys.exit(1)
    
    # Create output folder if it doesn't exist
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Supported extensions
    extensions = {'.png', '.jpg', '.jpeg', '.PNG', '.JPG', '.JPEG'}
    
    # Find all image files
    if recursive:
        image_files = [f for f in input_path.rglob('*') if f.suffix in extensions]
    else:
        image_files = [f for f in input_path.glob('*') if f.suffix in extensions]
    
    if not image_files:
        print(f"⚠️  No PNG or JPEG images found in {input_folder}")
        sys.exit(0)
    
    print(f"📁 Found {len(image_files)} image(s) to convert")
    print(f"📂 Input:  {input_path.absolute()}")
    print(f"📂 Output: {output_path.absolute()}")
    print()
    
    # Process each image
    success_count = 0
    failed_count = 0
    
    for img_file in image_files:
        # Generate output filename
        if recursive:
            # Preserve folder structure
            relative_path = img_file.relative_to(input_path)
            output_file = output_path / relative_path.with_suffix('.tiff')
            output_file.parent.mkdir(parents=True, exist_ok=True)
        else:
            output_file = output_path / f"{img_file.stem}.tiff"
        
        print(f"🔄 Converting: {img_file.name} → {output_file.name}")
        
        if convert_to_tiff(img_file, output_file):
            success_count += 1
            # Show file sizes
            input_size = img_file.stat().st_size / 1024  # KB
            output_size = output_file.stat().st_size / 1024  # KB
            print(f"   ✅ Done ({input_size:.1f} KB → {output_size:.1f} KB)")
        else:
            failed_count += 1
        
        print()
    
    # Summary
    print("=" * 50)
    print(f"✅ Successfully converted: {success_count}")
    if failed_count > 0:
        print(f"❌ Failed: {failed_count}")
    print(f"📂 Output folder: {output_path.absolute()}")


def main():
    parser = argparse.ArgumentParser(
        description='Convert PNG and JPEG images to TIFF format without quality loss',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s -i ./input -o ./output
  %(prog)s -i /path/to/images -o /path/to/tiffs
  %(prog)s -i ./photos -o ./tiffs -r  (recursive)
        '''
    )
    
    parser.add_argument(
        '-i', '--input',
        required=True,
        help='Input folder containing PNG/JPEG images'
    )
    
    parser.add_argument(
        '-o', '--output',
        required=True,
        help='Output folder for TIFF files'
    )
    
    parser.add_argument(
        '-r', '--recursive',
        action='store_true',
        help='Process subfolders recursively'
    )
    
    args = parser.parse_args()
    
    process_images(args.input, args.output, args.recursive)


if __name__ == '__main__':
    main()
