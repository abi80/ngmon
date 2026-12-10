""" Netgear Exporter for Prometheus. 
    Exposes Prometheus metrics for supported Netgear switches. 
    Polls the switches asynchronously and provides an endpoint for Prometheus to scrape the metrics
"""

from prometheus_client import Counter, Gauge, Histogram
from model.netgear_stats import NetgearStats

# Prometheus Metrics deifinition
switch_response_time_histogram = Histogram(
    'switch_response_time_seconds',
    'Response time of the switch in seconds',
    ['switch_ip', 'switch_name', 'firmware_version']
)

port_traffic_rx_mbytes_gauge = Counter(
    'port_traffic_rx_mbytes',
    'Received traffic on the port in MBytes',
    ['switch_ip', 'switch_name', 'port_number']
)

port_traffic_tx_mbytes_gauge = Counter(
    'port_traffic_tx_mbytes',
    'Transmitted traffic on the port in MBytes',
    ['switch_ip', 'switch_name', 'port_number']
)

port_connection_speed_gauge = Gauge(
    'port_connection_speed',
    'Connection speed of the port in Mbps',
    ['switch_ip', 'switch_name', 'port_number']
)

port_poe_status_gauge = Gauge(
    'port_poe_status',
    'PoE status of the port',
    ['switch_ip', 'switch_name', 'port_number']
)

port_poe_delivering_gauge = Gauge(
    'port_poe_delivering',
    'Whether PoE is delivering on the port (1 for True, 0 for False)',
    ['switch_ip', 'switch_name', 'port_number']
)

port_poe_class_gauge = Gauge(
    'port_poe_class',
    'PoE class of the port',
    ['switch_ip', 'switch_name', 'port_number']
)

port_poe_voltage_gauge = Gauge(
    'port_poe_voltage_V',
    'PoE voltage on the port in Volts',
    ['switch_ip', 'switch_name', 'port_number']
)

port_poe_current_gauge = Gauge(
    'port_poe_current_mA',
    'PoE current on the port in mA',
    ['switch_ip', 'switch_name', 'port_number']
)

port_poe_output_power_gauge = Gauge(
    'port_poe_output_power_W',
    'PoE output power on the port in Watts',
    ['switch_ip', 'switch_name', 'port_number']
)

port_poe_temperature_gauge = Gauge(
    'port_poe_temperature_C',
    'PoE temperature on the port in Celsius',
    ['switch_ip', 'switch_name', 'port_number']
)

def create_prometheus_metrics(stats_list: list[NetgearStats]):
    """ Create Prometheus metrics from NetgearStats object. """

    for switch_stats in stats_list:

        switch_response_time_histogram.labels(
            switch_ip=switch_stats.switch_info.switch_ip,
            switch_name=switch_stats.switch_info.switch_name,
            firmware_version=switch_stats.switch_info.switch_firmware
        ).observe(switch_stats.switch_info.response_time)

        for port in switch_stats.ports:
            port_number = port.port_number

            port_connection_speed_gauge.labels(
                switch_ip=switch_stats.switch_info.switch_ip,
                switch_name=switch_stats.switch_info.switch_name,
                port_number=port.port_number
            ).set(port.port_connection_speed)

            port_traffic_rx_mbytes_gauge.labels(
                switch_ip=switch_stats.switch_info.switch_ip,
                switch_name=switch_stats.switch_info.switch_name,
                port_number=port_number
            ).inc(port.port_traffic_rx_mbytes)

            port_traffic_tx_mbytes_gauge.labels(
                switch_ip=switch_stats.switch_info.switch_ip,
                switch_name=switch_stats.switch_info.switch_name,
                port_number=port_number
            ).inc(port.port_traffic_tx_mbytes)

            port_poe_status_gauge.labels(
                switch_ip=switch_stats.switch_info.switch_ip,
                switch_name=switch_stats.switch_info.switch_name,
                port_number=port_number
            ).set(1 if port.port_poe.port_poe_status == "on" else 0)

            port_poe_delivering_gauge.labels(
                switch_ip=switch_stats.switch_info.switch_ip,
                switch_name=switch_stats.switch_info.switch_name,
                port_number=port_number
            ).set(1 if port.port_poe.port_poe_delivering else 0)

            port_poe_class_gauge.labels(
                switch_ip=switch_stats.switch_info.switch_ip,
                switch_name=switch_stats.switch_info.switch_name,
                port_number=port_number
            ).set(port.port_poe.port_poe_class
                  if port.port_poe.port_poe_class is not None else 0)

            port_poe_voltage_gauge.labels(
                switch_ip=switch_stats.switch_info.switch_ip,
                switch_name=switch_stats.switch_info.switch_name,
                port_number=port_number
            ).set(port.port_poe.port_poe_voltage_V)

            port_poe_current_gauge.labels(
                switch_ip=switch_stats.switch_info.switch_ip,
                switch_name=switch_stats.switch_info.switch_name,
                port_number=port_number
            ).set(port.port_poe.port_poe_current_mA)

            port_poe_output_power_gauge.labels(
                switch_ip=switch_stats.switch_info.switch_ip,
                switch_name=switch_stats.switch_info.switch_name,
                port_number=port_number
            ).set(port.port_poe.port_poe_output_power_W)

            port_poe_temperature_gauge.labels(
                switch_ip=switch_stats.switch_info.switch_ip,
                switch_name=switch_stats.switch_info.switch_name,
                port_number=port_number
            ).set(port.port_poe.port_poe_temperature_C)
