

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefJuggernautIndicesType(enum.StrEnum):
    NONE = "NONE"
    TOPICS = "TOPICS"
    TRIPLES = "TRIPLES"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        topics: typing.Callable[[], T_Result],
        triples: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefJuggernautIndicesType.NONE:
            return none()
        if self is RepositoryWebrefJuggernautIndicesType.TOPICS:
            return topics()
        if self is RepositoryWebrefJuggernautIndicesType.TRIPLES:
            return triples()
