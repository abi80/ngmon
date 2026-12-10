# ngmon - Netgear Monitoring

`ngmon` is a FastAPI-based Prometheus exporter for [Supported Netgear switches](https://github.com/foxey/py-netgear-plus#supported-and-tested-netgear-modelsproducts-and-firmware-versions) from the [Plus Managed Network Switch](https://www.netgear.com/business/wired/switches/plus/). 
When Prometheus (or another client) requests `/metrics`, the app polls each configured switch, converts the returned switch and port statistics into Prometheus metrics, and responds with the metrics. The `/` endpoint returns a short message confirming that the exporter is running.

The project relies on the [py-netgear-plus](https://github.com/foxey/py-netgear-plus) for collecting information from the switches. 

## Project structure

- `src/ngmon/app.py` creates the FastAPI app, loads the switch configuration, defines the `/` and `/metrics` endpoints, and triggers switch polling.
- `src/ngmon/utils/switch_poller.py` connects to each switch and retrieves its statistics.
- `src/switch_client/switch_client.py` wraps the Netgear client operations, including login, stats retrieval, and logout.
- `src/model/switch.py` and `src/model/netgear_stats.py` define the validated switch configuration and the returned switch/port statistics.
- `src/ngmon/ngmon_exporter.py` defines and updates the Prometheus metrics.
- `config.yaml.example` shows the expected switch configuration.

## Configure switches

The app loads `config.yaml` from the project root by default. Start with the example and replace its placeholder values with your switch's details:

```bash
cp config.yaml.example config.yaml
```

Set `NGMON_CONFIG` to use a configuration file at another path:

```bash
export NGMON_CONFIG=/path/to/config.yaml
```

## Install and run

From the project root, sync the dependencies with [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

Start the app with Gunicorn and its Uvicorn ASGI worker:

```bash
uv run gunicorn --worker-class uvicorn_worker.UvicornWorker --bind 127.0.0.1:8000 ngmon.app:app
```

Gunicorn listens on `127.0.0.1:8000`. Visit <http://127.0.0.1:8000/> for the status message or <http://127.0.0.1:8000/metrics> to poll the configured switches and view Prometheus metrics. 
Each request to `/metrics` triggers a fresh poll.

## Run with Docker

Build the image from the project root:

```bash
docker build -t ngmon .
```

Run it with your local `config.yaml` mounted into the container:

```bash
docker run --rm -p 8000:8000 \
  -v "$PWD/config.yaml:/app/config.yaml:ro" \
  ngmon
```
