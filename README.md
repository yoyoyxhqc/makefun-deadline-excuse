# Competition Entry

A minimal, zero-dependency Python 3.13 program that creates `/output` (if it does not already exist) and writes the exact UTF-8 competition entry text to `/output/entry.txt` with deterministic, byte-for-byte identical output on every run.

## Requirements

- Python 3.13+ (standard library only, no network access required)
- Write permissions for `/output`

## Usage

```bash
python3 main.py
```

This creates `/output/entry.txt` containing the single-sentence entry with no extra whitespace or trailing newline.

## License

MIT License — see [LICENSE](LICENSE) for details.
