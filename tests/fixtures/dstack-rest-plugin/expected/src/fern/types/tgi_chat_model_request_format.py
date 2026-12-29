

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TgiChatModelRequestFormat(enum.StrEnum):
    """
    The serving format. Must be set to `tgi`
    """

    TGI = "tgi"

    def visit(self, tgi: typing.Callable[[], T_Result]) -> T_Result:
        if self is TgiChatModelRequestFormat.TGI:
            return tgi()
