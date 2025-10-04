
def format_with_commas(number:int|float, separator:str=","):
    """
    Format a number with a custom thousands separator.
    1000 -> 1,000
    """
    formatted = f"{number:,}"
    if separator != ",":
        formatted = formatted.replace(",", separator)
    return formatted
