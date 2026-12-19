# havenfetch

version:V1.0
Simple, dependency-free Python CLI tool that grabs a random SFW wallpaper from [Wallhaven](https://wallhaven.cc) and saves it straight to `~/Pictures`.

Uses the Wallhaven API to search and retrieve wallpapers. Requires an internet connection.

## Features

- Zero external dependencies (Python standard library only)
- One command, no interactive prompts
- Optional search query support
- Forces SFW results (`purity=100`)
- Automatically detects image file extensions

## Requirements

- Python 3
- Internet connection
- `make` (for installing via the Makefile)

## Install

```bash
git clone https://github.com/Redzd/havenfetch.git
cd havenfetch
make check
sudo make install
```

By default, havenfetch is installed to `/usr/local/bin/havenfetch`.

You can customize the installation prefix:

```bash
sudo make install PREFIX=/usr
```

## Usage

Fetch a random SFW wallpaper:

```bash
havenfetch
```

Fetch a random SFW wallpaper matching a query:

```bash
havenfetch minimalist
havenfetch "pixel art"
```

Search queries are passed directly to Wallhaven's search API.

Wallpapers are saved to `~/Pictures/wallhaven-<id>.<ext>`.

## Uninstall

```bash
sudo make uninstall
```

## License

MIT
