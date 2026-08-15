# Linux Deployment & Automation of a Flask ML Application

Project for the Fundamentals of Operating Systems course at ICAI (Universidad Pontificia Comillas). Paired project (with a classmate) covering deployment of a Flask application on Alpine Linux and a Bash/Python data pipeline over the Gowalla check-in dataset.

## What's in here

- **`install_packages.sh`** — installs all required system packages on Alpine Linux (`apk add`), checking first whether each is already installed.
- **`deploy_flask_app.sh`** — clones the base Flask application (a scikit-learn model trainer/server exposing `/train`, serving iris/wine/breast_cancer datasets), sets up a Python virtual environment (`venv_flask`), installs dependencies, and launches the server.
- **`gowalla_pipeline.sh`** — downloads and unpacks the Gowalla check-in dataset (per-city geolocation check-ins), then for each city: computes usage statistics in both Bash (`cut`/`sort`/`grep`/`wc`) and Python (`stats_gowalla.py`, for comparison), extracts the top-5 most active users (`top_n_selection.py`, using a hand-implemented heap sort rather than a library sort), and generates HTML maps (global per-city and per-user) via `generate_maps.py` / `generate_individual_maps.py`.
- **`stats_gowalla.py`** — parses the raw tab-separated Gowalla file and computes distinct users, distinct places, distinct rows, and check-in counts by month.
- **`top_n_selection.py`** — reads per-user visit counts and returns the top N users by visit count, sorted with a manually implemented max-heap heap sort. (Originally written jointly with a classmate as part of the paired project.)
- **`test_flask_endpoint.py`** — automates testing of the deployed Flask app's `/train` endpoint using `requests`, sweeping the train/test split ratio from 0.1 to 0.9 and downloading the resulting accuracy plot for each run.
- **`compare_execution.py`** — fills in the `compare_execution()` benchmark stub inside the base Flask app: naive matrix multiplication (310, 210, 400, 160-size matrices) timed sequentially vs. across 2 worker processes (`multiprocessing.Pool`), returning `(sequential_time, parallel_time)`.

## Why this project

The exercise combined two things: standing up and configuring a Linux VM (Alpine) from scratch to serve a real (professor-provided) Flask/scikit-learn application, and building an independent Bash + Python data pipeline to process and visualize a large real-world geolocation dataset (Gowalla), including a hand-written heap sort instead of relying on a built-in one.

## Running it

Requires an Alpine Linux VM (e.g. in VirtualBox). Run in order:

```bash
sh install_packages.sh    # system packages
sh deploy_flask_app.sh    # clone base app, venv, install deps, launch Flask server
sh gowalla_pipeline.sh    # download Gowalla data, run stats + maps pipeline
python3 test_flask_endpoint.py   # automated endpoint testing (run once the server from deploy_flask_app.sh is up)
```

## Note

This repository does not include the base Flask/scikit-learn application itself (cloned live from the professor's repository during setup), only the deployment scripts and the independently written Gowalla analysis pipeline.

## Author

Alejandro Corredera Bote — paired project (with a classmate) for Fundamentals of Operating Systems, 2nd year, Ingeniería Matemática e IA (ICAI).
