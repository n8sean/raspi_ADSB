# raspi_ADSB

Raspberry Pi Python collector that polls the **OpenSky Network API** for ADS-B aircraft state vectors and appends them to a CSV file.

This project uses the OpenSky REST API. It does **not** receive raw 1090 MHz ADS-B radio signals and does not need an SDR dongle.

The default bounding box in `src/adsb.py` covers the Lake City area of Seattle, Washington:

```text
(min latitude, max latitude, min longitude, max longitude)
(47.6603, 47.7848, -122.5274, -122.1747)
```

By default the collector runs anonymously (`use_credentials = False`), polls every 30 seconds, and keeps going for 300 minutes. Records are written to `data/airspace.csv`.

## Layout

```text
raspi_ADSB/
├── README.md
├── requirements.txt
├── .gitignore
├── .dockerignore
├── Dockerfile
├── src/
│   ├── adsb.py
│   └── config.example.py
└── data/.gitkeep
```

## Configuration

`src/adsb.py` reads `src/config.py`. That file is gitignored so credentials stay local.

```bash
cp src/config.example.py src/config.py
```

Edit `src/config.py` and set the keys the collector reads:

```python
adsb_srvc = {
    'user': 'YOUR_OPENSKY_USERNAME',
    'password': 'YOUR_OPENSKY_PASSWORD',
}
```

The example file uses placeholders only. If `src/config.py` is missing, the collector exits with a message telling you to copy the example file.

Anonymous polling is the default, so the placeholder values are enough to start. Set `use_credentials = True` in `src/adsb.py` only after you put real values in `src/config.py`.

OpenSky discontinued username/password basic authentication on March 18, 2026. Authenticated access now uses OAuth2 client credentials. This collector still reads the historical `user` / `password` keys and defaults to anonymous API access.

## Local setup

Python 3.11 or later is recommended.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp src/config.example.py src/config.py
python src/adsb.py
```

`opensky-api` is installed from the official OpenSky GitHub repository because it is not published on PyPI. `git` must be available for that install.

Output is appended to `data/airspace.csv`.

## Docker

Build the image from the repository root:

```bash
docker build -t raspi-adsb .
```

Run it with the local config file and a writable data directory:

```bash
cp src/config.example.py src/config.py
docker run --rm \
  -v "$(pwd)/src/config.py:/app/src/config.py:ro" \
  -v "$(pwd)/data:/app/data" \
  raspi-adsb
```

The container writes CSV output to `/app/data/airspace.csv`, which is the mounted `data/` directory on the host.

## Notes

- `src/config.py`, `data/*.csv`, virtualenvs, and Python cache files are ignored by git.
- No license file is included in this repository.
