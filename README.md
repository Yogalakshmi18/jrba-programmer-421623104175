\# Virtual Parcel Service (VPS)



\## Overview

A Python-based Virtual Parcel Service CLI application for managing parcel bookings, calculating delivery charges, exporting booking reports, and finding shortest delivery routes.



\## Features

\- Load and validate parcel bookings from CSV files.

\- Reject invalid and duplicate bookings with line numbers and reasons.

\- Calculate parcel charges based on service type.

\- Display booking summaries.

\- Export booking information to JSON.

\- Find shortest delivery routes using Dijkstra's algorithm.

\- Handle missing files and invalid towns without displaying tracebacks.



\## Project Structure

```text

jrba-programmer-421623104175/

├── algorithms.py

├── models.py

├── vps.py

├── bench.py

├── COMPLEXITY.md

├── README.md

├── data/

│   ├── bookings.csv

│   └── roads.csv

├── out/

└── tests/

```



\## Requirements

\- Python 3.10 or later

\- pytest



\## CLI Commands



| Command | Description |

|---|---|

| `python vps.py summary data/bookings.csv` | Display booking summary |

| `python vps.py export data/bookings.csv out/report.json` | Export bookings to JSON |

| `python vps.py route Tiruchirappalli Madurai` | Find shortest route |

| `python vps.py route Tiruchirappalli Madurai --roads data/roads.csv` | Specify roads CSV |



\## Validation

The sample booking dataset contains:

\- 11 valid bookings

\- 7 rejected records

\- Total charge: Rs 2085

\- Express: 4

\- Fragile: 3

\- Standard: 4



\## Route Finding

The application uses Dijkstra's shortest-path algorithm on an undirected weighted graph.



\## Testing

Run automated tests using:



```bash

pytest -v

```



\## Demo Video

A demonstration video will show the summary, JSON export, shortest route, invalid-town handling, missing-file handling, and automated test execution.

