

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TeragoogleDocumentInfoSectionType(enum.StrEnum):
    """
    Indicates format of 'tokens' field in all Section entries.
    """

    MDU = "MDU"
    TOKENSPACE = "TOKENSPACE"
    TERADOC = "TERADOC"

    def visit(
        self,
        mdu: typing.Callable[[], T_Result],
        tokenspace: typing.Callable[[], T_Result],
        teradoc: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TeragoogleDocumentInfoSectionType.MDU:
            return mdu()
        if self is TeragoogleDocumentInfoSectionType.TOKENSPACE:
            return tokenspace()
        if self is TeragoogleDocumentInfoSectionType.TERADOC:
            return teradoc()
