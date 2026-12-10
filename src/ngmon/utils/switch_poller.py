""" Asynchronous function to poll a switch. """

import json
import logging
from src.model.switch import Switch
from src.model.netgear_stats import NetgearStats
from src.switch_client.switch_client import SwitchClient

async def poll_switches(switches: list[Switch]) -> list[NetgearStats]:
    """ Asynchronously poll a list of switches and return their statistics.
    Args:
        switches (list[Switch]): The list of switches to be polled.
    Returns:
        list[NetgearStats]: A list of NetgearStats objects containing the polled data.
    """
    netgear_stats_list = []
    for switch in switches:
        logging.info("Polling switch %s at %s", switch.name, switch.ip_address)
        # Connect to the switch
        switch_client = SwitchClient(switch)
        await switch_client.login()

        # Retrieve switch statistics
        netgear_stats = await switch_client.get_switch_stats()
        logging.debug(json.dumps(netgear_stats.model_dump(), indent=4))

        # Append the stats to the list
        netgear_stats_list.append(netgear_stats)
        logging.info("Finished polling switch %s", switch.name)

        await switch_client.logout()

    return netgear_stats_list
