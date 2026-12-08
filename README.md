# fieldnotes

A tiny Python CLI that appends a UTC-timestamped note to `notes.txt` and echoes
the entry to the console.

## Requirements

Python 3.10+ (standard library only, no dependencies).

## Usage

```sh
python notes.py "test note"
# [2026-12-08T14:07:00Z] test note
```

- Each call appends one line to `notes.txt` in the **current working directory**
  (the file is created if it does not exist).
- Line format: `[YYYY-MM-DDTHH:MM:SSZ] <content>` (ISO 8601, UTC).
- The printed line is exactly what was written to the file.
- Newlines inside the note are collapsed to spaces so every entry stays on one line.
- Empty or whitespace-only notes are rejected with a non-zero exit code.

## Testing

```sh
python -m unittest -v
```

`notes.txt` is git-ignored, since it holds personal notes.
