

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoAmbisonicsAmbisonicsMetadataType(enum.StrEnum):
    TYPE_UNKNOWN = "TYPE_UNKNOWN"
    TYPE_PERIPHONIC = "TYPE_PERIPHONIC"
    TYPE_HORIZONTAL = "TYPE_HORIZONTAL"

    def visit(
        self,
        type_unknown: typing.Callable[[], T_Result],
        type_periphonic: typing.Callable[[], T_Result],
        type_horizontal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoAmbisonicsAmbisonicsMetadataType.TYPE_UNKNOWN:
            return type_unknown()
        if self is VideoAmbisonicsAmbisonicsMetadataType.TYPE_PERIPHONIC:
            return type_periphonic()
        if self is VideoAmbisonicsAmbisonicsMetadataType.TYPE_HORIZONTAL:
            return type_horizontal()
