

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetImagesRequestImageSubType(enum.StrEnum):
    IMAGE = "IMAGE"
    SCADA_SYMBOL = "SCADA_SYMBOL"

    def visit(self, image: typing.Callable[[], T_Result], scada_symbol: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetImagesRequestImageSubType.IMAGE:
            return image()
        if self is GetImagesRequestImageSubType.SCADA_SYMBOL:
            return scada_symbol()
