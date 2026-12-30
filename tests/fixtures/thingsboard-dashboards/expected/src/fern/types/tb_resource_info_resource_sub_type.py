

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TbResourceInfoResourceSubType(enum.StrEnum):
    """
    Resource sub type.
    """

    IMAGE = "IMAGE"
    SCADA_SYMBOL = "SCADA_SYMBOL"
    EXTENSION = "EXTENSION"
    MODULE = "MODULE"

    def visit(
        self,
        image: typing.Callable[[], T_Result],
        scada_symbol: typing.Callable[[], T_Result],
        extension: typing.Callable[[], T_Result],
        module: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TbResourceInfoResourceSubType.IMAGE:
            return image()
        if self is TbResourceInfoResourceSubType.SCADA_SYMBOL:
            return scada_symbol()
        if self is TbResourceInfoResourceSubType.EXTENSION:
            return extension()
        if self is TbResourceInfoResourceSubType.MODULE:
            return module()
