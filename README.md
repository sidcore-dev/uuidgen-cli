# uuidgen-cli

A small, dependency-free command-line tool that generates UUIDs using
Python's standard library — no need to open a REPL or paste into a web
generator.

## Why

Generating a UUID for a test fixture, a config key, or a quick script
shouldn't require pulling in a package or firing up a Python shell.
`uuidgen-cli` is a single command that does exactly that, with the
formatting options you actually reach for.

## Install

```bash
pip install .
```

This installs a `uuidgen-cli` command on your PATH.

## Usage

```bash
uuidgen-cli
```

Example output:

```
3f2504e0-4f89-11d3-9a0c-0305e82c3301
```

Generate several at once:

```bash
uuidgen-cli --count 3
```

```
c1a5f3a0-1b2c-4d3e-8f9a-0b1c2d3e4f5a
7e6d5c4b-3a29-4180-9f8e-7d6c5b4a3928
1a2b3c4d-5e6f-4708-9192-a3b4c5d6e7f8
```

Time-based, uppercase, no dashes:

```bash
uuidgen-cli --version 1 --upper --no-dashes
```

```
6BA7B8109DAD11D180B400C04FD430C8
```

### Options

| Flag          | Description                                              |
|---------------|------------------------------------------------------------|
| `--count N`   | Number of UUIDs to generate (default: 1)                   |
| `--version V` | UUID algorithm: `1` (time-based) or `4` (random, default)  |
| `--upper`     | Print UUIDs in uppercase                                   |
| `--no-dashes` | Strip hyphens from the output                              |

### Exit codes

- `0` — UUIDs generated and printed
- `2` — invalid arguments (e.g. `--count` less than 1)

## Development

```bash
pip install -e .
python -m unittest discover -s tests -v
```

## License

All rights reserved. This code is public for viewing and reference only —
no license is granted to use, copy, modify, or redistribute it. See
[LICENSE](LICENSE) for details.
