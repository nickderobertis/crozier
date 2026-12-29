

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetEndpointInpaintGetRequestParamsType(enum.StrEnum):
    INPAINT = "inpaint"

    def visit(self, inpaint: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetEndpointInpaintGetRequestParamsType.INPAINT:
            return inpaint()
