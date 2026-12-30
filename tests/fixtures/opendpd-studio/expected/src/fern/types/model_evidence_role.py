

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelEvidenceRole(enum.StrEnum):
    PA = "pa"
    DPD = "dpd"

    def visit(self, pa: typing.Callable[[], T_Result], dpd: typing.Callable[[], T_Result]) -> T_Result:
        if self is ModelEvidenceRole.PA:
            return pa()
        if self is ModelEvidenceRole.DPD:
            return dpd()
