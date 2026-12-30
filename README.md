# Fancy Text Generator

Type something and get it back in bold, italic, script, gothic, outline and monospace. You can paste it in places that don't let you change the font, like a bio or a username.

[![Typing a name and getting it back in seven styles](images/demo.gif)](https://giogioanni.github.io/fancy-text-gen/)

**[Try it in your browser](https://giogioanni.github.io/fancy-text-gen/)**

## How it works

These aren't fonts. Unicode has extra copies of the alphabet in different styles, and each one is in order. So if I know where the fancy A is, I can count from there to get any other letter.

A few letters aren't where they should be. The spot for the italic h is empty because Unicode already had one (ℎ) somewhere else. My first version didn't know that, so words like "the" came out broken. Now those letters are looked up separately, and the tests check every letter and number in every style.

## Run it

Needs Python 3. Nothing to install.

```bash
git clone https://github.com/Giogioanni/fancy-text-gen.git
cd fancy-text-gen
python fancy_text.py Hello there
```

Or use it in your own code:

```python
from fancy_text import fancy_text

print(fancy_text("Hello there", "script"))
```

Run the tests with `python -m unittest`.

## Limits

- Accented letters and emojis stay the same, there's no fancy version of them.
- Only bold, outline and monospace have their own numbers.
- Screen readers can have trouble with this kind of text, so don't use it for anything important.

## Files

- `fancy_text.py` - the program
- `test_fancy_text.py` - the tests
- `docs/` - the web page
