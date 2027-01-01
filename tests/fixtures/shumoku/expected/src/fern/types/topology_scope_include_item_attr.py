

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyScopeIncludeItemAttr(enum.StrEnum):
    NAME = "name"
    SUBNET = "subnet"
    METADATA = "metadata"

    def visit(
        self,
        name: typing.Callable[[], T_Result],
        subnet: typing.Callable[[], T_Result],
        metadata: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TopologyScopeIncludeItemAttr.NAME:
            return name()
        if self is TopologyScopeIncludeItemAttr.SUBNET:
            return subnet()
        if self is TopologyScopeIncludeItemAttr.METADATA:
            return metadata()
