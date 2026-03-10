import io
import base64
import logging
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

logger = logging.getLogger(__name__)

# Font paths — Pillow ships with a default font, but we try to find system fonts
# for better typography. Falls back to Pillow default if none found.
FONT_SEARCH_PATHS = [
    # Windows
    "C:/Windows/Fonts/arialbd.ttf",       # Arial Bold
    "C:/Windows/Fonts/arial.ttf",          # Arial
    "C:/Windows/Fonts/segoeui.ttf",        # Segoe UI
    "C:/Windows/Fonts/calibri.ttf",        # Calibri
    # Linux
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]

POSITION_MAP = {
    "top": (0.5, 0.08),
    "top-left": (0.05, 0.08),
    "top-right": (0.95, 0.08),
    "top-center": (0.5, 0.08),
    "center": (0.5, 0.5),
    "bottom": (0.5, 0.92),
    "bottom-left": (0.05, 0.92),
    "bottom-right": (0.95, 0.92),
    "bottom-center": (0.5, 0.92),
}

PRODUCT_POSITION_MAP = {
    "center": (0.5, 0.5),
    "left": (0.25, 0.5),
    "right": (0.75, 0.5),
    "foreground-center": (0.5, 0.6),
    "foreground-left": (0.3, 0.6),
    "foreground-right": (0.7, 0.6),
}

PRODUCT_SCALE_MAP = {
    "dominant": 0.45,
    "prominent": 0.35,
    "balanced": 0.28,
    "subtle": 0.20,
}

ASPECT_DIMENSIONS = {
    "1:1": (1080, 1080),
    "4:5": (1080, 1350),
    "16:9": (1920, 1080),
    "9:16": (1080, 1920),
    "square_1x1": (1080, 1080),
    "portrait_4x5": (1080, 1350),
    "landscape_16x9": (1920, 1080),
    "story_9x16": (1080, 1920),
}


def _find_font(bold: bool = True) -> str | None:
    """Find an available system font path."""
    for path in FONT_SEARCH_PATHS:
        if Path(path).exists():
            if bold and "Bold" not in path and "bd" not in path:
                continue
            return path
    # Fallback: return any available font
    for path in FONT_SEARCH_PATHS:
        if Path(path).exists():
            return path
    return None


def _load_font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Load a font at the given size, with fallback to default."""
    font_path = _find_font(bold)
    if font_path:
        return ImageFont.truetype(font_path, size)
    return ImageFont.load_default()


def _hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convert hex color string to RGB tuple. Handles '#RRGGBB' and 'RRGGBB'."""
    hex_color = hex_color.strip().lstrip("#")
    # Handle cases like "#34C759 (fresh green)" — take just the hex part
    hex_color = hex_color.split()[0].split("(")[0].strip()
    if len(hex_color) == 6:
        return tuple(int(hex_color[i : i + 2], 16) for i in (0, 2, 4))
    return (255, 255, 255)


def _add_text_with_shadow(
    draw: ImageDraw.ImageDraw,
    text: str,
    position: tuple[int, int],
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int],
    anchor: str = "mm",
    shadow_offset: int = 2,
    max_width: int | None = None,
):
    """Draw text with a dark shadow for readability over images."""
    # Word-wrap if max_width is set
    if max_width and hasattr(font, "getlength"):
        words = text.split()
        lines = []
        current = ""
        for word in words:
            test = f"{current} {word}".strip()
            if font.getlength(test) > max_width:
                if current:
                    lines.append(current)
                current = word
            else:
                current = test
        if current:
            lines.append(current)
    else:
        lines = [text]

    x, y = position
    line_height = font.size + 4 if hasattr(font, "size") else 24
    total_height = line_height * len(lines)

    # Adjust starting y so the block is centered on the given position
    if "m" in anchor:
        y -= total_height // 2

    for line in lines:
        # Shadow
        draw.text(
            (x + shadow_offset, y + shadow_offset),
            line,
            font=font,
            fill=(0, 0, 0, 180),
            anchor=anchor if anchor != "mm" else "mt",
        )
        # Main text
        draw.text(
            (x, y),
            line,
            font=font,
            fill=fill,
            anchor=anchor if anchor != "mm" else "mt",
        )
        y += line_height


def composite_ad(
    background_b64: str | None,
    product_b64: str | None,
    creative_concept: dict,
    ad_copy: dict,
    aspect_ratio: str = "1:1",
) -> dict:
    """
    Composite the final ad image:
    1. Background (from ComfyUI or placeholder)
    2. Product cutout overlay
    3. Text overlays (headline, CTA)

    Returns dict with 'image_data' (base64 PNG) and metadata.
    """
    width, height = ASPECT_DIMENSIONS.get(aspect_ratio, (1080, 1080))

    # --- Background ---
    if background_b64:
        bg_bytes = base64.b64decode(background_b64)
        background = Image.open(io.BytesIO(bg_bytes)).convert("RGBA")
        background = background.resize((width, height), Image.LANCZOS)
    else:
        # Placeholder gradient background using the creative concept colors
        background = _create_gradient_background(width, height, creative_concept)

    canvas = background.copy()

    # --- Product overlay ---
    if product_b64:
        product_bytes = base64.b64decode(product_b64)
        product_img = Image.open(io.BytesIO(product_bytes)).convert("RGBA")

        placement = creative_concept.get("product_placement", {})
        pos_key = placement.get("position", "foreground-center")
        scale_key = placement.get("scale", "prominent")

        scale_factor = PRODUCT_SCALE_MAP.get(scale_key, 0.35)
        pos_ratio = PRODUCT_POSITION_MAP.get(pos_key, (0.5, 0.6))

        # Scale product
        prod_max = int(min(width, height) * scale_factor)
        prod_w, prod_h = product_img.size
        ratio = min(prod_max / prod_w, prod_max / prod_h)
        new_w, new_h = int(prod_w * ratio), int(prod_h * ratio)
        product_img = product_img.resize((new_w, new_h), Image.LANCZOS)

        # Position
        paste_x = int(width * pos_ratio[0]) - new_w // 2
        paste_y = int(height * pos_ratio[1]) - new_h // 2
        paste_x = max(0, min(paste_x, width - new_w))
        paste_y = max(0, min(paste_y, height - new_h))

        canvas.paste(product_img, (paste_x, paste_y), product_img)

    # --- Text overlays ---
    draw = ImageDraw.Draw(canvas)

    # Color for text — default white, override if concept has color info
    text_color = (255, 255, 255)

    layout = creative_concept.get("layout", {})

    # Headline
    headline = ad_copy.get("headline", "")
    if headline:
        headline_pos_key = layout.get("headline_position", "top")
        hx_ratio, hy_ratio = POSITION_MAP.get(headline_pos_key, (0.5, 0.08))
        headline_font = _load_font(int(height * 0.045), bold=True)
        anchor = "mt" if "left" not in headline_pos_key else "lt"
        if "right" in headline_pos_key:
            anchor = "rt"
        _add_text_with_shadow(
            draw,
            headline,
            (int(width * hx_ratio), int(height * hy_ratio)),
            headline_font,
            text_color,
            anchor=anchor,
            max_width=int(width * 0.85),
        )

    # CTA
    cta_text = ad_copy.get("cta_text", "")
    if cta_text:
        cta_pos_key = layout.get("cta_position", "bottom-center")
        cx_ratio, cy_ratio = POSITION_MAP.get(cta_pos_key, (0.5, 0.92))
        cta_font = _load_font(int(height * 0.03), bold=True)

        cta_x = int(width * cx_ratio)
        cta_y = int(height * cy_ratio)

        # Draw CTA button background
        cta_length = cta_font.getlength(cta_text) if hasattr(cta_font, "getlength") else len(cta_text) * 12
        pad_x, pad_y = 30, 12
        btn_left = int(cta_x - cta_length / 2 - pad_x)
        btn_top = cta_y - pad_y
        btn_right = int(cta_x + cta_length / 2 + pad_x)
        btn_bottom = cta_y + int(height * 0.03) + pad_y

        # Rounded rectangle for CTA button
        draw.rounded_rectangle(
            [btn_left, btn_top, btn_right, btn_bottom],
            radius=8,
            fill=(255, 255, 255, 230),
        )
        draw.text(
            (cta_x, cta_y + 2),
            cta_text,
            font=cta_font,
            fill=(20, 20, 20),
            anchor="mt",
        )

    # Subheadline (smaller, below headline)
    subheadline = ad_copy.get("subheadline", "")
    if subheadline:
        sub_font = _load_font(int(height * 0.025), bold=False)
        headline_pos_key = layout.get("headline_position", "top")
        hx_ratio, hy_ratio = POSITION_MAP.get(headline_pos_key, (0.5, 0.08))
        sub_y = int(height * hy_ratio) + int(height * 0.06)
        _add_text_with_shadow(
            draw,
            subheadline,
            (int(width * hx_ratio), sub_y),
            sub_font,
            (230, 230, 230),
            anchor="mt",
            max_width=int(width * 0.8),
        )

    # --- Convert to bytes ---
    output = io.BytesIO()
    canvas.convert("RGB").save(output, format="PNG", quality=95)
    output.seek(0)
    final_b64 = base64.b64encode(output.read()).decode()

    return {
        "image_data": final_b64,
        "width": width,
        "height": height,
        "format": "png",
    }


def _create_gradient_background(width: int, height: int, creative_concept: dict) -> Image.Image:
    """Create a gradient placeholder background when ComfyUI is unavailable."""
    color_info = creative_concept.get("visual_style", {}).get("color_palette", {})
    primary_hex = color_info.get("primary", "#1a1a2e")
    secondary_hex = color_info.get("secondary", "#16213e")

    try:
        c1 = _hex_to_rgb(primary_hex)
        c2 = _hex_to_rgb(secondary_hex)
    except Exception:
        c1 = (26, 26, 46)
        c2 = (22, 33, 62)

    img = Image.new("RGBA", (width, height))
    draw = ImageDraw.Draw(img)

    for y in range(height):
        ratio = y / height
        r = int(c1[0] * (1 - ratio) + c2[0] * ratio)
        g = int(c1[1] * (1 - ratio) + c2[1] * ratio)
        b = int(c1[2] * (1 - ratio) + c2[2] * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b, 255))

    return img
