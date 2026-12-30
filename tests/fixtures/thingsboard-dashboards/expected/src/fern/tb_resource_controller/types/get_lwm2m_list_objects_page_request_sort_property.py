

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetLwm2MListObjectsPageRequestSortProperty(enum.StrEnum):
    ID = "id"
    NAME = "name"

    def visit(self, id: typing.Callable[[], T_Result], name: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetLwm2MListObjectsPageRequestSortProperty.ID:
            return id()
        if self is GetLwm2MListObjectsPageRequestSortProperty.NAME:
            return name()
