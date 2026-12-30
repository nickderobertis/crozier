

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogicalResultFileConfidenceEncoding(enum.StrEnum):
    """
    Optional task-declared structure confidence encoding.
    """

    PLDDT_BFACTOR = "plddt_bfactor"

    def visit(self, plddt_bfactor: typing.Callable[[], T_Result]) -> T_Result:
        if self is LogicalResultFileConfidenceEncoding.PLDDT_BFACTOR:
            return plddt_bfactor()
