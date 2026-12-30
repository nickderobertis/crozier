

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreHtmlTextProtoType(enum.StrEnum):
    HTML_DESCRIPTION = "HTML_DESCRIPTION"

    def visit(self, html_description: typing.Callable[[], T_Result]) -> T_Result:
        if self is GeostoreHtmlTextProtoType.HTML_DESCRIPTION:
            return html_description()
