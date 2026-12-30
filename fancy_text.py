import sys
import unicodedata

# The first fancy A, a and 0 of each style. The rest follow in order.
STYLES = {
    "bold": "𝐀𝐚𝟎",
    "italic": "𝐴𝑎",
    "bold italic": "𝑨𝒂",
    "script": "𝓐𝓪",
    "gothic": "𝕬𝖆",
    "outline": "𝔸𝕒𝟘",
    "monospace": "𝙰𝚊𝟶",
}

# Letters that Unicode keeps somewhere else
MOVED = {
    "italic": {"h": "ℎ"},
    "outline": {"C": "ℂ", "H": "ℍ", "N": "ℕ", "P": "ℙ", "Q": "ℚ", "R": "ℝ", "Z": "ℤ"},
}


def fancy_letter(letter, style):
    if letter in MOVED.get(style, {}):
        return MOVED[style][letter]
    for first, last, fancy_first in zip("Aa0", "Zz9", STYLES[style]):
        if first <= letter <= last:
            return chr(ord(fancy_first) + ord(letter) - ord(first))
    return letter


def fancy_text(text, style="bold"):
    if style not in STYLES:
        raise ValueError(f"Style '{style}' not supported.")
    return "".join(fancy_letter(letter, style) for letter in text)


def plain_text(text):
    # Unicode keeps track of which plain letter each fancy one came from
    return unicodedata.normalize("NFKC", text)


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or input("Type something: ")
    text = plain_text(text)
    for style in STYLES:
        print(f"{style:12} {fancy_text(text, style)}")
    print(f"{'plain':12} {text}")
