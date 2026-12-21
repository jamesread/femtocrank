# Marketing screenshots

Repeatable screenshots of the FemtoCrank demo pages, used in the project
README and indexed by `screenshot-manifest.yaml` (generated; do not edit).

## Requirements

- `repo-helper` (with Chrome/Chromium and a matching `chromedriver`)
- `python3`, `curl`

## Regenerate

```bash
make screenshots              # from the repo root
make -C var/marketing/screenshots
```

This starts a throwaway static server on `127.0.0.1:18510` serving the
committed demo pages (`index.html`, `tests/*.html`), captures every section
in `screenshots.ini` at 1280x800, regenerates `screenshot-manifest.yaml`, and
always stops the server afterwards.

To browse the pages the way they are captured, run `make up`, open
<http://127.0.0.1:18510/>, then run `make down`.

## Adding or changing a screenshot

Edit `screenshots.ini`. Every section needs `title` and `description`
(reused as the README caption), and dark variants set
`script = scripts/dark.py, scripts/prepare.py` and `theme = dark` and go last,
because repo-helper shares one browser session across captures. Then run
`make` and update the README's Screenshots section to match.
