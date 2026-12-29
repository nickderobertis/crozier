

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KubernetesVolumeConfigurationRequestType(enum.StrEnum):
    VOLUME = "volume"

    def visit(self, volume: typing.Callable[[], T_Result]) -> T_Result:
        if self is KubernetesVolumeConfigurationRequestType.VOLUME:
            return volume()
