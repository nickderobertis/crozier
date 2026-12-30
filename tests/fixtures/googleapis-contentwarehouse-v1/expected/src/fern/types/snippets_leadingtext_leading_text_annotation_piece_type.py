

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SnippetsLeadingtextLeadingTextAnnotationPieceType(enum.StrEnum):
    SEPARATED = "SEPARATED"
    JOINED = "JOINED"

    def visit(self, separated: typing.Callable[[], T_Result], joined: typing.Callable[[], T_Result]) -> T_Result:
        if self is SnippetsLeadingtextLeadingTextAnnotationPieceType.SEPARATED:
            return separated()
        if self is SnippetsLeadingtextLeadingTextAnnotationPieceType.JOINED:
            return joined()
