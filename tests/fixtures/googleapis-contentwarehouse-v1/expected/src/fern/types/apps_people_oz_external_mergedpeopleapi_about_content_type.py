

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiAboutContentType(enum.StrEnum):
    TEXT_PLAIN = "TEXT_PLAIN"
    TEXT_HTML = "TEXT_HTML"

    def visit(self, text_plain: typing.Callable[[], T_Result], text_html: typing.Callable[[], T_Result]) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiAboutContentType.TEXT_PLAIN:
            return text_plain()
        if self is AppsPeopleOzExternalMergedpeopleapiAboutContentType.TEXT_HTML:
            return text_html()
