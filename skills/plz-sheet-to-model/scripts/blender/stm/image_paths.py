"""Safe image output names for data read from untrusted Blender files."""

import hashlib


_WINDOWS_RESERVED_NAMES = {
    "CON",
    "PRN",
    "AUX",
    "NUL",
    *(f"COM{number}" for number in range(1, 10)),
    *(f"LPT{number}" for number in range(1, 10)),
}


def safe_image_filename(name):
    """Return a single safe, collision-resistant filename for an image data-block name."""
    original = str(name)
    safe = "".join(char if char.isalnum() or char in "._-" else "_" for char in original)
    safe = safe.strip(". ") or "image"

    if safe.split(".", 1)[0].upper() in _WINDOWS_RESERVED_NAMES:
        safe = "_" + safe

    if safe != original:
        digest = hashlib.sha256(original.encode("utf-8")).hexdigest()[:8]
        safe = f"{safe}-{digest}"

    return safe + ".png"
