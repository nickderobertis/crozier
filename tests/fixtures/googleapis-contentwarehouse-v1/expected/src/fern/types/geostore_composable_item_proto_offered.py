

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreComposableItemProtoOffered(enum.StrEnum):
    """
    Represents if an item is offered at a business. For TYPE_JOB, this represents if this job is offered by the corresponding business
    """

    OFFERED_UNSPECIFIED = "OFFERED_UNSPECIFIED"
    OFFERED = "OFFERED"
    OFFERED_NOT = "OFFERED_NOT"
    OFFERED_ON_WEBSITE = "OFFERED_ON_WEBSITE"

    def visit(
        self,
        offered_unspecified: typing.Callable[[], T_Result],
        offered: typing.Callable[[], T_Result],
        offered_not: typing.Callable[[], T_Result],
        offered_on_website: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreComposableItemProtoOffered.OFFERED_UNSPECIFIED:
            return offered_unspecified()
        if self is GeostoreComposableItemProtoOffered.OFFERED:
            return offered()
        if self is GeostoreComposableItemProtoOffered.OFFERED_NOT:
            return offered_not()
        if self is GeostoreComposableItemProtoOffered.OFFERED_ON_WEBSITE:
            return offered_on_website()
