

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunpodVolumeConfigurationRequestType(enum.StrEnum):
    VOLUME = "volume"

    def visit(self, volume: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunpodVolumeConfigurationRequestType.VOLUME:
            return volume()
