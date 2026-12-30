

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostorePointCurvatureProtoCurvatureStatus(enum.StrEnum):
    CURVATURE_UNSPECIFIED = "CURVATURE_UNSPECIFIED"
    CURVATURE_UNKNOWN = "CURVATURE_UNKNOWN"

    def visit(
        self, curvature_unspecified: typing.Callable[[], T_Result], curvature_unknown: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GeostorePointCurvatureProtoCurvatureStatus.CURVATURE_UNSPECIFIED:
            return curvature_unspecified()
        if self is GeostorePointCurvatureProtoCurvatureStatus.CURVATURE_UNKNOWN:
            return curvature_unknown()
