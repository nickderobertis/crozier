

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelEndpointOrderBy(enum.StrEnum):
    """
    The canonical list of possible orderings of Model Bundles.
    """

    NEWEST = "newest"
    OLDEST = "oldest"
    ALPHABETICAL = "alphabetical"

    def visit(
        self,
        newest: typing.Callable[[], T_Result],
        oldest: typing.Callable[[], T_Result],
        alphabetical: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ModelEndpointOrderBy.NEWEST:
            return newest()
        if self is ModelEndpointOrderBy.OLDEST:
            return oldest()
        if self is ModelEndpointOrderBy.ALPHABETICAL:
            return alphabetical()
