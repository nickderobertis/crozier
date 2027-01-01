

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutTopologiesByIdCompositionRequestScopeIncludeItemAttr(enum.StrEnum):
    NAME = "name"
    SUBNET = "subnet"
    METADATA = "metadata"

    def visit(
        self,
        name: typing.Callable[[], T_Result],
        subnet: typing.Callable[[], T_Result],
        metadata: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutTopologiesByIdCompositionRequestScopeIncludeItemAttr.NAME:
            return name()
        if self is PutTopologiesByIdCompositionRequestScopeIncludeItemAttr.SUBNET:
            return subnet()
        if self is PutTopologiesByIdCompositionRequestScopeIncludeItemAttr.METADATA:
            return metadata()
