

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LensDiscoveryStyleStyleImageTypeSignalsVersion(enum.StrEnum):
    VERSION_UNKNOWN = "VERSION_UNKNOWN"
    STYLE_IMAGE_TYPE_V1 = "STYLE_IMAGE_TYPE_V1"

    def visit(
        self, version_unknown: typing.Callable[[], T_Result], style_image_type_v1: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is LensDiscoveryStyleStyleImageTypeSignalsVersion.VERSION_UNKNOWN:
            return version_unknown()
        if self is LensDiscoveryStyleStyleImageTypeSignalsVersion.STYLE_IMAGE_TYPE_V1:
            return style_image_type_v1()
