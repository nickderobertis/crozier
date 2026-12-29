

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GraphNodeCardinality(enum.StrEnum):
    """
    Cardinality for this node when hydrated:
    - "one": Node can only contain one entity, returns single Entity object
    - "many": Node can contain multiple entities, returns array of Entity objects
    If not specified, defaults to "many" (returns array)
    """

    ONE = "one"
    MANY = "many"

    def visit(self, one: typing.Callable[[], T_Result], many: typing.Callable[[], T_Result]) -> T_Result:
        if self is GraphNodeCardinality.ONE:
            return one()
        if self is GraphNodeCardinality.MANY:
            return many()
