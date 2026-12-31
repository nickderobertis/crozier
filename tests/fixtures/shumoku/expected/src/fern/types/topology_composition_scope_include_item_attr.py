

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyCompositionScopeIncludeItemAttr(enum.StrEnum):
    NAME = "name"
    SUBNET = "subnet"
    METADATA = "metadata"

    def visit(
        self,
        name: typing.Callable[[], T_Result],
        subnet: typing.Callable[[], T_Result],
        metadata: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TopologyCompositionScopeIncludeItemAttr.NAME:
            return name()
        if self is TopologyCompositionScopeIncludeItemAttr.SUBNET:
            return subnet()
        if self is TopologyCompositionScopeIncludeItemAttr.METADATA:
            return metadata()
