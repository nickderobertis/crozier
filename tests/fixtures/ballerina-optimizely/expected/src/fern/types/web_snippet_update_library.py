

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebSnippetUpdateLibrary(enum.StrEnum):
    """
    The prefered jQuery library version you would like to use with your snippet. If you do not want to include jQuery, set include_jquery to false
    """

    JQUERY1113TRIM = "jquery-1.11.3-trim"
    JQUERY1113FULL = "jquery-1.11.3-full"
    JQUERY164TRIM = "jquery-1.6.4-trim"
    JQUERY164FULL = "jquery-1.6.4-full"
    NONE = "none"

    def visit(
        self,
        jquery1113trim: typing.Callable[[], T_Result],
        jquery1113full: typing.Callable[[], T_Result],
        jquery164trim: typing.Callable[[], T_Result],
        jquery164full: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebSnippetUpdateLibrary.JQUERY1113TRIM:
            return jquery1113trim()
        if self is WebSnippetUpdateLibrary.JQUERY1113FULL:
            return jquery1113full()
        if self is WebSnippetUpdateLibrary.JQUERY164TRIM:
            return jquery164trim()
        if self is WebSnippetUpdateLibrary.JQUERY164FULL:
            return jquery164full()
        if self is WebSnippetUpdateLibrary.NONE:
            return none()
