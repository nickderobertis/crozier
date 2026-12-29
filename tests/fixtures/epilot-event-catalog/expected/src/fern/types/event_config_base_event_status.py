

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventConfigBaseEventStatus(enum.StrEnum):
    """
    Status of the event
    """

    ACTIVE = "active"
    DEPRECATED = "deprecated"
    DRAFT = "draft"
    DISABLED = "disabled"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        deprecated: typing.Callable[[], T_Result],
        draft: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventConfigBaseEventStatus.ACTIVE:
            return active()
        if self is EventConfigBaseEventStatus.DEPRECATED:
            return deprecated()
        if self is EventConfigBaseEventStatus.DRAFT:
            return draft()
        if self is EventConfigBaseEventStatus.DISABLED:
            return disabled()
