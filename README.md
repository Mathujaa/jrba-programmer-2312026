# Vaigai Parcel Service

A Python command-line tool for checking courier bookings, calculating charges, and finding the shortest road route between towns. It keeps valid bookings even when other rows in the same CSV file contain errors.

## Features

- **Booking validation & summary:** Loads CSV bookings, skips blank lines, rejects malformed rows with line numbers and reasons, and summarizes valid parcels and revenue.
- **JSON export:** Exports valid parcels (in input order), rejected rows, valid count, and total charge to JSON, creating parent directories automatically.
- **Shortest route finder:** Builds a bidirectional road network and computes the shortest path using Dijkstra's algorithm (`heapq`).
- **Billing & parcel models:** Supports `standard`, `express`, and `fragile` parcel pricing, status transitions, volumetric weight, discounts, and GST calculation.

## Technologies Used

- Python 3.10+ (standard library: `argparse`, `csv`, `heapq`, `json`, `math`, `pathlib`, `re`, `sys`, `collections`)
- `pytest` for unit and CLI testing
- GitHub Actions for automated CI testing

## Project Structure

```text
.
├── .github/workflows/tests.yml
├── data/
│   ├── bookings.csv
│   └── roads.csv
├── tests/
│   └── test_vps.py
├── .gitignore
├── BUGS.md
├── COMPLEXITY.md
├── README.md
├── algorithms.py
├── bench.py
├── billing.py
├── models.py
├── requirements.txt
└── vps.py
```

## Setup

Use Python 3.10 or newer and run commands from the repository root:

```powershell
git clone https://github.com/Mathujaa/jrba-programmer-2312026.git
cd jrba-programmer-2312026
python -m venv .venv
.\.venv\Scripts\Activate.ps1   # macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

## CLI Commands

| Command | Example | Result |
|---|---|---|
| `summary` | `python vps.py summary data/bookings.csv` | Prints valid and rejected counts, total charge, and counts by service. |
| `export` | `python vps.py export data/bookings.csv out/report.json` | Creates the output directory if needed and writes valid parcels, rejected rows, valid count, and total charge to JSON. |
| `route` | `python vps.py route Tiruchirappalli Madurai` | Prints the shortest route and distance. Add `--roads path/to/roads.csv` to use a different road network. |

### Expected Sample Outputs

```text
$ python vps.py summary data/bookings.csv
Valid bookings: 11
Rejected rows: 7
Total charge: Rs 2085
By service: express=4, fragile=3, standard=4
```

```text
$ python vps.py route Tiruchirappalli Madurai
Tiruchirappalli -> Dindigul -> Madurai (165 km)
```

Two known towns with no connecting route print `No route from <start> to <end>` and exit with code `0`. An unknown town or missing input file prints an error to `stderr` and exits with code `1`.

## Tests & Benchmarks

Run the full test suite:

```powershell
python -m pytest -v
```

GitHub Actions (`.github/workflows/tests.yml`) also runs `pytest` automatically on pushes and pull requests.

Run the search performance benchmark:

```powershell
python bench.py
```

## Documentation

- [Algorithm Complexity Analysis](COMPLEXITY.md)
- [Billing Bug Notes](BUGS.md)
