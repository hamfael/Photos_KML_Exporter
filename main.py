import os
import shutil
import tkinter as tk
from tkinter import filedialog

from src.exif_processor import get_exif_data
from src.image_processor import create_thumbnail
from src.kml_generator import KmlExporter

def main():
    # Setup directories
    root = tk.Tk()
    root.withdraw()
    
    print("Select the folder containing your photos:")
    input_dir = filedialog.askdirectory(title="Select Photo Folder")
    if not input_dir:
        print("No folder selected. Exiting.")
        return

    output_kmz = os.path.join(input_dir, "photos_export.kmz")
    temp_dir = os.path.join(input_dir, "temp_kml_files")
    
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
    os.makedirs(temp_dir)

    exporter = KmlExporter(output_kmz)
    
    # Supported image extensions
    extensions = ('.jpg', '.jpeg', '.JPG', '.JPEG')
    files = [f for f in os.listdir(input_dir) if f.lower().endswith(extensions)]
    
    if not files:
        print("No images found in the selected folder.")
        return

    print(f"Processing {len(files)} images...")

    for filename in files:
        file_path = os.path.join(input_dir, filename)
        exif_data = get_exif_data(file_path)
        
        if exif_data:
            # Create thumbnail
            thumb_name = f"thumb_{filename}"
            thumb_path = os.path.join(temp_dir, thumb_name)
            if create_thumbnail(file_path, thumb_path):
                exporter.add_placemark(filename, file_path, thumb_path, exif_data)
                print(f"Added: {filename}")
        else:
            print(f"Skipping {filename}: No GPS data found.")

    # Save KMZ
    exporter.save()
    print(f"\nSuccess! KMZ saved to: {output_kmz}")
    
    # Cleanup temp directory
    shutil.rmtree(temp_dir)

if __name__ == "__main__":
    main()