import os
import subprocess
import sys
from pathlib import Path


def convert_mov_to_mp4(directory):
    """Convert all .mov files in the given directory to .mp4 using ffmpeg."""
    mov_files = list(Path(directory).glob("*.mov"))
    
    if not mov_files:
        print(f"No .mov files found in {directory}")
        return
    
    print(f"Found {len(mov_files)} .mov file(s) to convert")
    
    for mov_file in mov_files:
        mp4_file = mov_file.with_suffix(".mp4")
        cmd = [
            "ffmpeg",
            "-i", str(mov_file),
            "-c:v", "libx264",
            "-c:a", "aac",
            "-movflags", "+faststart",
            str(mp4_file)
        ]
        
        print(f"Converting {mov_file.name}...")
        try:
            subprocess.run(cmd, check=True)
            print(f"✓ Successfully converted to {mp4_file.name}")
        except subprocess.CalledProcessError as e:
            print(f"✗ Error converting {mov_file.name}: {e}")


if __name__ == "__main__":
    # Default to class1, but allow specifying a different class
    if len(sys.argv) > 1:
        class_num = sys.argv[1]
        directory = f"class{class_num}"
    else:
        directory = "class1"
    
    if os.path.isdir(directory):
        convert_mov_to_mp4(directory)
    else:
        print(f"Directory '{directory}' not found")
