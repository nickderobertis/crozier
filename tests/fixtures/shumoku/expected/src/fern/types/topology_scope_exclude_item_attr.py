

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyScopeExcludeItemAttr(enum.StrEnum):
    NAME = "name"
    SUBNET = "subnet"
    METADATA = "metadata"

    def visit(
        self,
        name: typing.Callable[[], T_Result],
        subnet: typing.Callable[[], T_Result],
        metadata: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TopologyScopeExcludeItemAttr.NAME:
            return name()
        if self is TopologyScopeExcludeItemAttr.SUBNET:
            return subnet()
        if self is TopologyScopeExcludeItemAttr.METADATA:
            return metadata()
