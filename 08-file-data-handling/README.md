# Module 08 — File & Data Handling

## Topics
`open/read/write`, `with`, `pathlib`, `os`, `shutil`, `glob`, CSV, JSON,
JSONL, Excel basics, XML/YAML basics, encoding, large-file handling.

## Key ideas

- **`open(path, mode)`** modes: `"r"` read, `"w"` write (truncates),
  `"a"` append, `"rb"/"wb"` binary. Always prefer the **`with`**
  statement — it guarantees the file is closed even on error.
- **`pathlib.Path`**: the modern, cross-platform way to build/inspect
  paths (`Path("data") / "file.csv"`, `.exists() .name .suffix
  .parent`), preferred over raw string concatenation.
- **`os`** / **`shutil`**: `os.listdir, os.makedirs, os.remove` for
  filesystem ops; `shutil.copy, shutil.move, shutil.rmtree` for
  higher-level file/dir operations.
- **`glob`**: pattern-match filenames — `glob.glob("data/*.csv")`.
- **CSV**: `csv.reader`/`csv.writer` for raw rows, `csv.DictReader`/
  `DictWriter` for header-aware dict rows.
- **JSON**: `json.load/dump` (files), `json.loads/dumps` (strings) —
  maps directly to Python dicts/lists.
- **JSONL** (JSON Lines): one JSON object per line — the standard format
  for streaming/large ML datasets; read/write line by line.
- **Excel basics**: `openpyxl` (or pandas, Module 12) to read/write
  `.xlsx`.
- **XML/YAML basics**: `xml.etree.ElementTree` for XML;
  `yaml.safe_load/dump` (PyYAML) for YAML config files.
- **Encoding**: always pass `encoding="utf-8"` explicitly when opening
  text files — avoids platform-dependent surprises.
- **Large files**: don't `.read()` everything into memory — iterate line
  by line, or process in chunks (this is exactly what Pandas'
  `chunksize=` does in Module 12).

This module's mini project — **CSV → Python → Clean data → JSON** — is
the core shape of an **ETL pipeline** and a preview of RAG document
processing (ingest → clean → structure).

## Run it

```bash
python3 examples.py
python3 mini_project.py
```
