from exif import Image as ExifImage

def dms_to_dd(degrees, minutes, seconds, reference):
    """Converts Degrees, Minutes, Seconds to Decimal Degrees."""
    dd = degrees + minutes / 60 + seconds / 3600
    if reference in ['S', 'W']:
        dd = -dd
    return dd

def get_exif_data(image_path):
    """Extracts GPS coordinates and date from image EXIF data."""
    try:
        with open(image_path, 'rb') as f:
            img = ExifImage(f)
            
        if not img.has_exif:
            return None
        
        # Check for GPS coordinates
        if hasattr(img, 'gps_latitude') and hasattr(img, 'gps_longitude'):
            lat = dms_to_dd(img.gps_latitude[0], img.gps_latitude[1], img.gps_latitude[2], img.gps_latitude_ref)
            lon = dms_to_dd(img.gps_longitude[0], img.gps_longitude[1], img.gps_longitude[2], img.gps_longitude_ref)
            
            date_time = getattr(img, 'datetime_original', 'N/A')
            make = getattr(img, 'make', 'Unknown')
            model = getattr(img, 'model', 'Unknown')
            
            return {
                'lat': lat,
                'lon': lon,
                'datetime': date_time,
                'make': make,
                'model': model
            }
    except Exception as e:
        print(f"Error reading EXIF from {image_path}: {e}")
    return None
