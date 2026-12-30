

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityDniExtendedNewsPreviewsVersion(enum.StrEnum):
    """
    The default version is V0 (for backward compatibility).
    """

    VERSION_UNSPECIFIED = "VERSION_UNSPECIFIED"
    V0 = "V0"
    V1 = "V1"
    V2 = "V2"

    def visit(
        self,
        version_unspecified: typing.Callable[[], T_Result],
        v0: typing.Callable[[], T_Result],
        v1: typing.Callable[[], T_Result],
        v2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityDniExtendedNewsPreviewsVersion.VERSION_UNSPECIFIED:
            return version_unspecified()
        if self is QualityDniExtendedNewsPreviewsVersion.V0:
            return v0()
        if self is QualityDniExtendedNewsPreviewsVersion.V1:
            return v1()
        if self is QualityDniExtendedNewsPreviewsVersion.V2:
            return v2()
