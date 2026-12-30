

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoAmbisonicsAmbisonicsMetadataNormalization(enum.StrEnum):
    NORMALIZATION_UNKNOWN = "NORMALIZATION_UNKNOWN"
    NORMALIZATION_SN3D = "NORMALIZATION_SN3D"

    def visit(
        self, normalization_unknown: typing.Callable[[], T_Result], normalization_sn3d: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is VideoAmbisonicsAmbisonicsMetadataNormalization.NORMALIZATION_UNKNOWN:
            return normalization_unknown()
        if self is VideoAmbisonicsAmbisonicsMetadataNormalization.NORMALIZATION_SN3D:
            return normalization_sn3d()
