def fancy_text(text: str, style: str = "bold") -> str:
    #Converts plain text to a fancy Unicode style.
    #Supported styles are 'bold', 'italic', 'monospace'
    styles = {
        "bold": lambda c: chr(ord(c) + 0x1D400 - ord('A')) if c.isalpha() and c.isupper() else
                        chr(ord(c) + 0x1D41A - ord('a')) if c.isalpha() and c.islower() else c,
        "italic": lambda c: chr(ord(c) + 0x1D434 - ord('A')) if c.isalpha() and c.isupper() else
                            chr(ord(c) + 0x1D44E - ord('a')) if c.isalpha() and c.islower() else c,
        "monospace": lambda c: chr(ord(c) + 0x1D670 - ord('A')) if c.isalpha() and c.isupper() else
                            chr(ord(c) + 0x1D68A - ord('a')) if c.isalpha() and c.islower() else
                            chr(ord(c) + 0x1D7F6 - ord('0')) if c.isdigit() else c
    }
    if style not in styles:
        raise ValueError(f"Style '{style}' not supported.")
    return ''.join(styles[style](c) for c in text)

if __name__ == "__main__":
    sample = "Hello World 123"
    print("Bold:", fancy_text(sample, "bold"))
    print("Italic:", fancy_text(sample, "italic"))
    print("Monospace:", fancy_text(sample, "monospace"))