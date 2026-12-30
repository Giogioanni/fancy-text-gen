# Fancy Text Generator

Type something and get it back in bold, italic, script, gothic, outline and monospace, or paste fancy text to turn it back to plain. It works in places that don't let you change the font, like a bio or a username.

[![Typing a name and getting it back in different styles](images/demo.gif)](https://giogioanni.github.io/fancy-text-gen/)

**[Try it in your browser](https://giogioanni.github.io/fancy-text-gen/)**

## How it works

These aren't fonts. Unicode has extra copies of the alphabet in different styles, and each one is in order. So if I know where the fancy A is, I can count from there to get any other letter.

A few letters aren't where they should be. The spot for the italic h is empty because Unicode already had one (ℎ) somewhere else. My first version didn't know that, so words like "the" came out broken. Now those letters are looked up separately, and the tests check every letter and number in every style.

## Can it get past a spam filter?

Yes. I used about 5,200 real text messages to train and test a small spam filter, then rewrote the spam it hadn't seen in each style. It went from catching 94% to 17% or less.

![Spam caught in each style](images/spam_caught.png)

The styles that got 17% don't have their own numbers, so phone numbers and prizes were still readable. Turning the text back to plain first fixed it for every style.

This was a small filter I trained myself, so it doesn't mean this works on Gmail. The full test is in [spam_test.ipynb](spam_test.ipynb).

## Run it

Needs Python 3. Nothing to install.

```bash
git clone https://github.com/Giogioanni/fancy-text-gen.git
cd fancy-text-gen
python fancy_text.py Hello there
```

Or use it in your own code:

```python
from fancy_text import fancy_text, plain_text

fancy = fancy_text("Hello there", "script")
print(fancy)
print(plain_text(fancy))
```

Run the tests with `python -m unittest`. The notebook needs a few packages: `pip install -r requirements.txt`.

## Limits

- Accented letters and emojis stay the same, there's no fancy version of them.
- Only bold, outline and monospace have their own numbers.
- It can't undo look-alike letters from other alphabets, like the Russian "а".
- Screen readers can have trouble with this kind of text, so don't use it for anything important.

## Files

- `fancy_text.py` - the program
- `test_fancy_text.py` - the tests
- `spam_test.ipynb` - the spam filter test
- `docs/` - the web page

The messages are from the [SMS Spam Collection](https://doi.org/10.24432/C5CC84) by Tiago Almeida and José Hidalgo (CC BY 4.0).
