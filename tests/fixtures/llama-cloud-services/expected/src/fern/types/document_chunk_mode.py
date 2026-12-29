

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentChunkMode(enum.StrEnum):
    """
    How to chunk documents.
    """

    PAGE = "PAGE"
    SECTION = "SECTION"

    def visit(self, page: typing.Callable[[], T_Result], section: typing.Callable[[], T_Result]) -> T_Result:
        if self is DocumentChunkMode.PAGE:
            return page()
        if self is DocumentChunkMode.SECTION:
            return section()
