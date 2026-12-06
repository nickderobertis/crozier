

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ObservationType(enum.StrEnum):
    WX_OBSERVATION_STATION = "wx:ObservationStation"

    def visit(self, wx_observation_station: typing.Callable[[], T_Result]) -> T_Result:
        if self is ObservationType.WX_OBSERVATION_STATION:
            return wx_observation_station()
