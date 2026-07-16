# Google Keep Quotes to Phone Wallpapers

This project turns quotes from Google Keep into disposable phone-wallpaper images.

## Recovery authority

Google Keep notes labeled `Commonplace` are the source of truth. The local
`Keep/` Takeout directory is an import, `quotes.json` is an extracted
intermediate file, and `images/` contains generated output. All three paths are
excluded from Git because they can be recreated and should not make a checkout
dirty.

## Regenerate wallpapers

1. Export Google Keep through Google Takeout.
2. Extract the exported `Keep` directory into `inspirational-wallpapers/Keep`.
3. Install dependencies and run the pipeline:

```bash
poetry install --no-root
poetry run python inspirational-wallpapers/main.py
```

The pipeline selects notes labeled `Commonplace`, writes `quotes.json`, and
renders phone-sized JPEG files into `images/`.
