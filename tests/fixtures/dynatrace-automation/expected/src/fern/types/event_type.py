

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventType(enum.StrEnum):
    """
    Grail event type.
    """

    EVENTS = "events"
    BIZEVENTS = "bizevents"

    def visit(self, events: typing.Callable[[], T_Result], bizevents: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventType.EVENTS:
            return events()
        if self is EventType.BIZEVENTS:
            return bizevents()
