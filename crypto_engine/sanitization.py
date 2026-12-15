import os
import hashlib
import numpy as np
from PIL import Image
import io

def calculate_sha256(filepath_or_bytes):
    """Calculates SHA-256 hash of a file or byte array."""
    h = hashlib.sha256()
    if isinstance(filepath_or_bytes, (str, bytes, os.PathLike)) and os.path.isfile(filepath_or_bytes):
        with open(filepath_or_bytes, 'rb') as f:
            while chunk := f.read(65536):
                h.update(chunk)
    elif isinstance(filepath_or_bytes, bytes):
        h.update(filepath_or_bytes)
    return h.hexdigest()

def calculate_phash(image, hash_size=8):
    """
    Computes a 64-bit Perceptual Hash (pHash) using discrete cosine transform principles.
    Allows testing whether two images are visually identical even if metadata differs.
    """
    img = image.convert('L').resize((hash_size, hash_size), Image.Resampling.LANCZOS)
    pixels = np.array(img.getdata(), dtype=float)
    avg = pixels.mean()
    diff = pixels > avg
    # Convert binary array to hex string
    return ''.join(['1' if bit else '0' for bit in diff])

def apply_key_driven_transposition(image, key_seed=42):
    """
    Classical Transposition / Permutation Layer (Syllabus Unit 1).
    Applies a reversible key-driven spatial block permutation across the image.
    This demonstrates the pre-processing transposition phase in our hybrid cascade.
    """
    img_array = np.array(image)
    h, w, c = img_array.shape
    
    # Work on a standard resized grid for clean block swapping
    block_size = 16
    grid_h = h // block_size
    grid_w = w // block_size

    # Extract blocks
    blocks = []
    for r in range(grid_h):
        for col in range(grid_w):
            blk = img_array[r*block_size:(r+1)*block_size, col*block_size:(col+1)*block_size]
            blocks.append(blk)

    # Keyed pseudo-random shuffle
    rng = np.random.RandomState(key_seed)
    perm_indices = rng.permutation(len(blocks))
    
    scrambled_array = img_array.copy()
    idx = 0
    for r in range(grid_h):
        for col in range(grid_w):
            permuted_block = blocks[perm_indices[idx]]
            scrambled_array[r*block_size:(r+1)*block_size, col*block_size:(col+1)*block_size] = permuted_block
            idx += 1

    return Image.fromarray(scrambled_array)

def sanitize_image(input_path, output_path, permuted_preview_path=None, transposition_seed=42):
    """
    Deterministic Sanitization Pipeline:
    1. Reads raw image pixel data purely as uncompressed RGB matrix (dropping all EXIF/XMP).
    2. Generates a Classical Transposition visual demonstration image.
    3. Writes out a pure sanitized image with zero metadata chunks.
    4. Computes SHA-256 before/after and perceptual fidelity verification.
    """
    original_sha256 = calculate_sha256(input_path)
    
    with Image.open(input_path) as img:
        original_format = img.format or 'JPEG'
        # Compute original perceptual hash
        orig_phash = calculate_phash(img)
        
        # Strip all metadata by reconstructing purely from raster data
        data = list(img.getdata())
        clean_img = Image.new(img.mode, img.size)
        clean_img.putdata(data)

        # Generate transposition preview for demonstration if requested
        if permuted_preview_path:
            transposed_img = apply_key_driven_transposition(clean_img.convert('RGB'), key_seed=transposition_seed)
            transposed_img.save(permuted_preview_path, format='JPEG', quality=85)

        # Save sanitized image with zero EXIF parameters
        save_format = 'PNG' if original_format == 'PNG' else 'JPEG'
        if save_format == 'JPEG':
            clean_img.convert('RGB').save(output_path, format='JPEG', quality=95, optimize=True)
        else:
            clean_img.save(output_path, format='PNG', optimize=True)

    sanitized_sha256 = calculate_sha256(output_path)
    
    # Verify sanitized image has NO metadata
    with Image.open(output_path) as verified_img:
        sanitized_phash = calculate_phash(verified_img)
        exif_after = verified_img.getexif()
        remaining_tags_count = len(exif_after.items()) if exif_after else 0

    # Hamming distance between pHashes (0 means identical human visual perception)
    hamming_dist = sum(c1 != c2 for c1, c2 in zip(orig_phash, sanitized_phash))
    visual_fidelity_score = max(0, 100 - (hamming_dist * 1.5))

    return {
        "original_sha256": original_sha256,
        "sanitized_sha256": sanitized_sha256,
        "remaining_metadata_tags": remaining_tags_count,
        "sanitization_verified": (remaining_tags_count == 0),
        "visual_fidelity_percentage": round(visual_fidelity_score, 1),
        "sanitized_path": output_path
    }
