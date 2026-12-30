

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemoryType(enum.StrEnum):
    """
    Its group.
    """

    PREFERENCE = "preference"
    PROFILE = "profile"
    TOPIC = "topic"
    AREA = "area"
    PERSON = "person"

    def visit(
        self,
        preference: typing.Callable[[], T_Result],
        profile: typing.Callable[[], T_Result],
        topic: typing.Callable[[], T_Result],
        area: typing.Callable[[], T_Result],
        person: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MemoryType.PREFERENCE:
            return preference()
        if self is MemoryType.PROFILE:
            return profile()
        if self is MemoryType.TOPIC:
            return topic()
        if self is MemoryType.AREA:
            return area()
        if self is MemoryType.PERSON:
            return person()
