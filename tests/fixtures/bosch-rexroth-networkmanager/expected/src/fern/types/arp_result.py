

import typing

from .mac_addresses import MacAddresses

ArpResult = typing.Dict[str, MacAddresses]
"""
Arp response, list of mac addresses by ip address
"""
