

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyCompositionScopeExcludeItemAttr(enum.StrEnum):
    NAME = "name"
    SUBNET = "subnet"
    METADATA = "metadata"

    def visit(
        self,
        name: typing.Callable[[], T_Result],
        subnet: typing.Callable[[], T_Result],
        metadata: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TopologyCompositionScopeExcludeItemAttr.NAME:
            return name()
        if self is TopologyCompositionScopeExcludeItemAttr.SUBNET:
            return subnet()
        if self is TopologyCompositionScopeExcludeItemAttr.METADATA:
            return metadata()
