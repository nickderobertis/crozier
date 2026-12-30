

import typing

from .connection import Connection
from .connection_v2 import ConnectionV2

L2VpnServiceIdBody = typing.Union[Connection, ConnectionV2]
