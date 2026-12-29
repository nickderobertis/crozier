

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreakType(enum.StrEnum):
    """
    Detected break type.
    """

    TYPE_UNSPECIFIED = "TYPE_UNSPECIFIED"
    SPACE = "SPACE"
    WIDE_SPACE = "WIDE_SPACE"
    HYPHEN = "HYPHEN"

    def visit(
        self,
        type_unspecified: typing.Callable[[], T_Result],
        space: typing.Callable[[], T_Result],
        wide_space: typing.Callable[[], T_Result],
        hyphen: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreakType.TYPE_UNSPECIFIED:
            return type_unspecified()
        if self is GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreakType.SPACE:
            return space()
        if self is GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreakType.WIDE_SPACE:
            return wide_space()
        if self is GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreakType.HYPHEN:
            return hyphen()
