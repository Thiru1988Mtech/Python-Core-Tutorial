# Module 03 — Strings

## Topics
Indexing, slicing, string methods, formatting, f-strings, escape
characters, raw/multiline strings, Unicode, encoding/decoding, regex
basics.

## Key ideas

- **Indexing**: `s[0]` first char, `s[-1]` last char. Strings are
  immutable — `s[0] = "x"` raises `TypeError`.
- **Slicing**: `s[start:stop:step]` — `stop` is exclusive. `s[::-1]`
  reverses a string.
- **Common methods**: `.upper() .lower() .strip() .split() .join()
  .replace() .find() .startswith() .endswith() .isdigit() .isalpha()
  .format()`.
- **f-strings** (3.6+): `f"{value}"`, with format specs `f"{pi:.2f}"`,
  and even inline expressions `f"{a + b}"`.
- **Escape characters**: `\n \t \\ \' \"` etc. **Raw strings** (`r"..."`)
  disable escapes — essential for regex and Windows paths.
  **Multiline strings** use triple quotes `"""..."""`.
- **Unicode / encoding**: Python 3 strings are Unicode by default.
  `s.encode("utf-8")` → `bytes`; `b.decode("utf-8")` → `str` again.
- **Regex basics** (`re` module): `re.search`, `re.match`, `re.findall`,
  `re.sub`, with patterns like `\d+`, `\w+`, `^...$`.

This module's mini project (a text/data cleaner) is a direct preview of
**RAG document preprocessing** — cleaning raw text before it's chunked
and embedded.

## Run it

```bash
python3 examples.py
python3 mini_project.py
```
