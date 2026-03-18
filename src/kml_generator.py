import simplekml

class KmlExporter:
    """Handles the creation and saving of KMZ files."""
    def __init__(self, output_path):
        self.kml = simplekml.Kml()
        self.output_path = output_path
        
    def add_placemark(self, filename, file_path, thumb_path, exif_data):
        """Adds a placemark to the KML with the given data and thumbnail."""
        pnt = self.kml.newpoint(name=filename, coords=[(exif_data['lon'], exif_data['lat'])])
        
        # Add images to KMZ (simplekml will move them into the archive)
        full_img_kmz_path = self.kml.addfile(file_path)
        thumb_img_kmz_path = self.kml.addfile(thumb_path)
        
        # Set icon as thumbnail
        pnt.style.iconstyle.icon.href = thumb_img_kmz_path
        pnt.style.iconstyle.scale = 1.0
        
        # Set description balloon
        description = f"""
        <div style="font-family: Arial, sans-serif; max-width: 400px;">
            <h3>{filename}</h3>
            <img src="{full_img_kmz_path}" width="100%" />
            <p><b>Data:</b> {exif_data['datetime']}</p>
            <p><b>Câmera:</b> {exif_data['make']} {exif_data['model']}</p>
            <p><b>Coordenadas:</b> {exif_data['lat']:.6f}, {exif_data['lon']:.6f}</p>
        </div>
        """
        pnt.description = description
        
    def save(self):
        """Saves the KMZ file to the output path."""
        self.kml.savekmz(self.output_path)
