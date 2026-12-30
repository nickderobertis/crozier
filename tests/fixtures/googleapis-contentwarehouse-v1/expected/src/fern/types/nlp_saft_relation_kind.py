

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftRelationKind(enum.StrEnum):
    ENTITY = "ENTITY"
    ATTRIBUTE = "ATTRIBUTE"

    def visit(self, entity: typing.Callable[[], T_Result], attribute: typing.Callable[[], T_Result]) -> T_Result:
        if self is NlpSaftRelationKind.ENTITY:
            return entity()
        if self is NlpSaftRelationKind.ATTRIBUTE:
            return attribute()
