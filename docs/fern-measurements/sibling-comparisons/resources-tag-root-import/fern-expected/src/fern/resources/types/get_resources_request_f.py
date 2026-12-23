

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetResourcesRequestF(enum.StrEnum):
    JSON = "json"
    HTML = "html"

    def visit(self, json: typing.Callable[[], T_Result], html: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetResourcesRequestF.JSON:
            return json()
        if self is GetResourcesRequestF.HTML:
            return html()
