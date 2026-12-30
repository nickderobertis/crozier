

import typing

from ...types.dlna_status import DlnaStatus
from ...types.ha_status import HaStatus

CastStatusResponse = typing.Union[DlnaStatus, HaStatus]
