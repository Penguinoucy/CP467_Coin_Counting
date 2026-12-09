"""Draw predictions with markers that remain visible in resized previews."""


def draw_detections(image, coins):
    """Return a marked copy without changing the image or predictions supplied."""
    import cv2

    result = image.copy()
    height, width = result.shape[:2]
    scale = min(height, width)
    green = (0, 255, 0)
    black = (0, 0, 0)
    white = (255, 255, 255)
    thickness = max(2, round(scale * 0.003))
    marker_size = max(15, round(scale * 0.025))

    for coin in coins:
        centre = (round(coin["x"]), round(coin["y"]))
        if "radius" in coin:
            radius = max(1, round(coin["radius"]))
            # A black outline keeps the green circle readable on light surfaces.
            cv2.circle(result, centre, radius, black, thickness + 2, cv2.LINE_AA)
            cv2.circle(result, centre, radius, green, thickness, cv2.LINE_AA)
        # Both methods get a large cross at each predicted centre.
        for colour, stroke in ((black, thickness + 2), (green, thickness)):
            cv2.drawMarker(
                result, centre, colour, cv2.MARKER_CROSS,
                marker_size, stroke, cv2.LINE_AA,
            )

    # Size the label relative to the original photo, before run.py resizes it.
    text = f"Detected coins: {len(coins)}"
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = max(0.6, scale / 900)
    padding = max(8, round(scale * 0.015))
    (text_width, text_height), baseline = cv2.getTextSize(
        text, font, font_scale, thickness,
    )
    if text_width + 2 * padding > width:
        font_scale *= max(1, width - 2 * padding) / max(1, text_width)
        (text_width, text_height), baseline = cv2.getTextSize(
            text, font, font_scale, thickness,
        )
    cv2.rectangle(
        result, (0, 0),
        (min(width - 1, text_width + 2 * padding),
         min(height - 1, text_height + baseline + 2 * padding)),
        black, -1,
    )
    cv2.putText(
        result, text, (padding, padding + text_height), font,
        font_scale, white, thickness, cv2.LINE_AA,
    )
    return result
