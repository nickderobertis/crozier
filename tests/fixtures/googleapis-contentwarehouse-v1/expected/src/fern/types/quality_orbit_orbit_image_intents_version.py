

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityOrbitOrbitImageIntentsVersion(enum.StrEnum):
    """
    Represents the version. Filled in Amarna (main version controller).
    """

    V_UNSPECIFIED = "V_UNSPECIFIED"
    V20230925 = "V_20230925"

    def visit(self, v_unspecified: typing.Callable[[], T_Result], v20230925: typing.Callable[[], T_Result]) -> T_Result:
        if self is QualityOrbitOrbitImageIntentsVersion.V_UNSPECIFIED:
            return v_unspecified()
        if self is QualityOrbitOrbitImageIntentsVersion.V20230925:
            return v20230925()
