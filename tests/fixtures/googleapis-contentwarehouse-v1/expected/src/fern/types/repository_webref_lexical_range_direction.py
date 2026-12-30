

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefLexicalRangeDirection(enum.StrEnum):
    """
    Direction defines the relation between the measurable aspect and the facet.
    """

    MEASURABLE_ASPECT_DIRECTION_UNSPECIFIED = "MEASURABLE_ASPECT_DIRECTION_UNSPECIFIED"
    MEASURABLE_ASPECT_INCREASING = "MEASURABLE_ASPECT_INCREASING"
    MEASURABLE_ASPECT_DECREASING = "MEASURABLE_ASPECT_DECREASING"

    def visit(
        self,
        measurable_aspect_direction_unspecified: typing.Callable[[], T_Result],
        measurable_aspect_increasing: typing.Callable[[], T_Result],
        measurable_aspect_decreasing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefLexicalRangeDirection.MEASURABLE_ASPECT_DIRECTION_UNSPECIFIED:
            return measurable_aspect_direction_unspecified()
        if self is RepositoryWebrefLexicalRangeDirection.MEASURABLE_ASPECT_INCREASING:
            return measurable_aspect_increasing()
        if self is RepositoryWebrefLexicalRangeDirection.MEASURABLE_ASPECT_DECREASING:
            return measurable_aspect_decreasing()
