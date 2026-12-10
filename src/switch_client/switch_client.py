""" Script to interact with a Netgear switch using py_netgear_plus
"""

import py_netgear_plus
import model.netgear_stats
import model.switch

class SwitchClient():
    """ Client to interact with a Netgear switch """
    def __init__(self, switch: model.switch.Switch):
        self.switch = switch
        self.client = None  # Will hold the py_netgear_plus.NetgearSwitchConnector instance

    async def login(self):
        """ Login to the switch """
        self.client = py_netgear_plus.NetgearSwitchConnector(
            self.switch.ip_address,
            self.switch.password
        )
        self.client.autodetect_model()
        self.client.get_login_cookie()

    async def _get_switch_infos(self):
        """ Get switch information """
        return self.client.get_switch_infos()

    async def get_switch_stats(self):
        """ Create Netgear stats from switch information """
        data = await self._get_switch_infos()
        return model.netgear_stats.create_netgear_stats(
            data,
            switch_ports=self.switch.ports
        )

    async def logout(self):
        """ Logout from the switch """
        self.client.delete_login_cookie()
