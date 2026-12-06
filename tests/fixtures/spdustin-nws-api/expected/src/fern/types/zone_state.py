

import typing

from .state_territory_code import StateTerritoryCode
from .zone_state_one import ZoneStateOne

ZoneState = typing.Union[StateTerritoryCode, typing.Optional[ZoneStateOne]]
