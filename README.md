# Fancy Text Generator

A simple, Pythonic tool to convert plain text into fancy Unicode styles (bold, italic, monospace).

## Features

- Converts text to **bold**, *italic*, or `monospace` Unicode styles
- Easy to use and extend
- No external dependencies

## Usage

```python
from src.main import fancy_text

text = "Hello World 123"
print(fancy_text(text, "bold"))
print(fancy_text(text, "italic"))
print(fancy_text(text, "monospace"))
```

## Running

```bash
python src/main.py
```

## Testing

```bash
python -m unittest tests/test_fance_text.py
```

## License

MIT