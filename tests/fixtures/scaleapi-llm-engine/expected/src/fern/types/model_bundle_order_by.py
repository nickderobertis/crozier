

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelBundleOrderBy(enum.StrEnum):
    """
    The canonical list of possible orderings of Model Bundles.
    """

    NEWEST = "newest"
    OLDEST = "oldest"

    def visit(self, newest: typing.Callable[[], T_Result], oldest: typing.Callable[[], T_Result]) -> T_Result:
        if self is ModelBundleOrderBy.NEWEST:
            return newest()
        if self is ModelBundleOrderBy.OLDEST:
            return oldest()
