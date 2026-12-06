

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ObservationStationType(enum.StrEnum):
    WX_OBSERVATION_STATION = "wx:ObservationStation"

    def visit(self, wx_observation_station: typing.Callable[[], T_Result]) -> T_Result:
        if self is ObservationStationType.WX_OBSERVATION_STATION:
            return wx_observation_station()
