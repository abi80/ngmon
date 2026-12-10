""" Module defining data models and helper functions for Netgear switch statistics. """

import logging
from typing import Optional
from pydantic import BaseModel

class SwitchInfo(BaseModel):
    """ Information about the switch itself, such as IP, name, serial number, firmware,
        and response time.
    """
    switch_ip: str
    led_status: str
    switch_name: str
    switch_serial_number: str
    switch_bootloader: str
    switch_firmware: str
    response_time: float

class PortPOE(BaseModel):
    """ Power over Ethernet (PoE) information for a specific port. """
    port_poe_status: str
    port_poe_delivering: bool
    port_poe_class: Optional[int]
    port_poe_voltage_V: float
    port_poe_current_mA: float
    port_poe_output_power_W: float
    port_poe_temperature_C: float
    port_poe_fault: str

class PortStats(BaseModel):
    """ Statistics and status for a specific port. """
    port_number: int
    port_status: str
    port_modus_speed: bool
    port_connection_speed: int
    port_traffic_rx_mbytes: float
    port_traffic_tx_mbytes: float
    port_speed_rx_mbytes: float
    port_speed_tx_mbytes: float
    port_poe: PortPOE

class NetgearStats(BaseModel):
    """ Overall statistics for the Netgear switch, including switch info and port stats. """
    switch_info: SwitchInfo
    ports: list[PortStats]

def create_netgear_stats(data: dict, switch_ports: int=8) -> NetgearStats:
    """ Create a NetgearStats object from a dictionary of switch data. """

    logging.debug("Creating NetgearStats from data: %s", data)

    switch_info=SwitchInfo(
            switch_ip=data.get("switch_ip", ""),
            led_status=data.get("led_status", ""),
            switch_name=data.get("switch_name", ""),
            switch_serial_number=data.get("switch_serial_number", ""),
            switch_bootloader=data.get("switch_bootloader", ""),
            switch_firmware=data.get("switch_firmware", ""),
            response_time=data.get("response_time_s", 0.0)
        )

    ports = []
    for i in range(1, switch_ports+1):
        port_stats = PortStats(
            port_number=i,
            port_status=data.get(f"port_{i}_status", ""),
            port_modus_speed=data.get(f"port_{i}_modus_speed", False),
            port_connection_speed=data.get(f"port_{i}_connection_speed", 0),
            port_traffic_rx_mbytes=data.get(f"port_{i}_sum_rx_mbytes", 0.0),
            port_traffic_tx_mbytes=data.get(f"port_{i}_sum_tx_mbytes", 0.0),
            port_speed_rx_mbytes=data.get(f"port_{i}_speed_rx_mbytes", 0.0),
            port_speed_tx_mbytes=data.get(f"port_{i}_speed_tx_mbytes", 0.0),
            port_poe=PortPOE(
                port_poe_status=data.get(f"port_{i}_poe_status", ""),
                port_poe_delivering=data.get(f"port_{i}_poe_delivering", False),
                port_poe_class=data.get(f"port_{i}_poe_class", None),
                port_poe_voltage_V=data.get(f"port_{i}_poe_voltage", 0.0),
                port_poe_current_mA=data.get(f"port_{i}_poe_current", 0.0),
                port_poe_output_power_W=data.get(f"port_{i}_poe_output_power", 0.0),
                port_poe_temperature_C=data.get(f"port_{i}_poe_temperature", 0.0),
                port_poe_fault=data.get(f"port_{i}_poe_fault", "")
            )
        )
        ports.append(port_stats)

    netgear_stats = NetgearStats(
        switch_info=switch_info,
        ports=ports
    )
    return netgear_stats
