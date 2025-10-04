
def shade_color(hex_color:str, percent: int):
    """
    Lightens or darkens a HEX color by the given percent.
    Positive percent -> darker
    Negative percent -> lighter
    """
    hex_color = hex_color.lstrip('#')
    r, g, b = [int(hex_color[i:i+2], 16) for i in (0, 2, 4)]
    factor = 1 - percent / 100
    r, g, b = [int(c * factor) for c in (r, g, b)]
    return f'#{r:02x}{g:02x}{b:02x}'
