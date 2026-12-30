

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRoadSignComponentProtoType(enum.StrEnum):
    """
    This type of content represented by this sign component.
    """

    TYPE_TEXT = "TYPE_TEXT"

    def visit(self, type_text: typing.Callable[[], T_Result]) -> T_Result:
        if self is GeostoreRoadSignComponentProtoType.TYPE_TEXT:
            return type_text()
