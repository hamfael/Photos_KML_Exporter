from PIL import Image

def create_thumbnail(image_path, thumb_path, size=(200, 200)):
    """Creates a thumbnail of the image."""
    try:
        with Image.open(image_path) as img:
            img.thumbnail(size)
            img.save(thumb_path)
            return True
    except Exception as e:
        print(f"Error creating thumbnail for {image_path}: {e}")
    return False
