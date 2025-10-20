def get_display_width(text):
    display_width = 0
    for c in text:
        display_width += 2 if ord(c) > 127 else 1
    return display_width