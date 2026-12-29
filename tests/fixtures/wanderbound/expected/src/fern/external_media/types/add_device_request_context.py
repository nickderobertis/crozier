

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AddDeviceRequestContext(enum.StrEnum):
    STEP = "step"
    COVER = "cover"

    def visit(self, step: typing.Callable[[], T_Result], cover: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddDeviceRequestContext.STEP:
            return step()
        if self is AddDeviceRequestContext.COVER:
            return cover()
