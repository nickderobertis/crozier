

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ObjectsReadApiGetDataObjectRequestFormat(enum.StrEnum):
    XML = "xml"
    JSON = "json"

    def visit(self, xml: typing.Callable[[], T_Result], json: typing.Callable[[], T_Result]) -> T_Result:
        if self is ObjectsReadApiGetDataObjectRequestFormat.XML:
            return xml()
        if self is ObjectsReadApiGetDataObjectRequestFormat.JSON:
            return json()
