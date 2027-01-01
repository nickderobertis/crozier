

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutTopologiesByIdCompositionRequestScopeExcludeItemAttr(enum.StrEnum):
    NAME = "name"
    SUBNET = "subnet"
    METADATA = "metadata"

    def visit(
        self,
        name: typing.Callable[[], T_Result],
        subnet: typing.Callable[[], T_Result],
        metadata: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutTopologiesByIdCompositionRequestScopeExcludeItemAttr.NAME:
            return name()
        if self is PutTopologiesByIdCompositionRequestScopeExcludeItemAttr.SUBNET:
            return subnet()
        if self is PutTopologiesByIdCompositionRequestScopeExcludeItemAttr.METADATA:
            return metadata()
