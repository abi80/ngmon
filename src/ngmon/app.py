""" Netgear Exporter for Prometheus
This script is a FastAPI application that exposes Prometheus metrics for Netgear switches.
It polls the switches asynchronously and provides an endpoint for Prometheus to scrape the metrics.
Endpoints:
    - /metrics: Exposes Prometheus metrics.
    - /: A simple index endpoint to indicate that the Netgear Exporter is active.
"""

import logging
import os
from pathlib import Path

import yaml
from fastapi import FastAPI, Response
from prometheus_client import make_asgi_app, REGISTRY, generate_latest
from model.switch import Switch
from src.ngmon.utils.switch_poller import poll_switches
from ngmon.ngmon_exporter import create_prometheus_metrics

app = FastAPI(debug=True)

metrics_app = make_asgi_app()

CONFIG_PATH = Path(
    os.environ.get("NGMON_CONFIG", Path(__file__).resolve().parents[2] / "config.yaml"))
with CONFIG_PATH.open(encoding="utf-8") as config_file:
    config = yaml.safe_load(config_file) or {}

switches_config = config.get("switches", []) if isinstance(config, dict) else config
SWITCHES = [Switch(**switch) for switch in switches_config]

@app.get("/metrics")
async def poll_switches_endpoint():
    """
    Endpoint to expose Prometheus metrics asynchronously.
    This endpoint will be called by Prometheus to scrape the metrics.
    """
    logging.info("Switch polling initiated")
    for switch in SWITCHES:
        logging.info("Polling switch %s at %s", switch.name, switch.ip_address)
        stats = await poll_switches([switch])
        create_prometheus_metrics(stats)
    logging.info("Switch polling completed")
    return Response(
        content=generate_latest(REGISTRY),
        media_type="text/plain"
    )

@app.get("/")
async def index():
    """ Index endpoint to indicate that the Netgear Exporter is active. """
    return {"message": "Netgear Exporter is active. Go to /metrics to see the Prometheus metrics."}
