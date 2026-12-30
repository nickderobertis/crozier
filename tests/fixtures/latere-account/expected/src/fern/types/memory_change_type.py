

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemoryChangeType(enum.StrEnum):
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
        if self is MemoryChangeType.PREFERENCE:
            return preference()
        if self is MemoryChangeType.PROFILE:
            return profile()
        if self is MemoryChangeType.TOPIC:
            return topic()
        if self is MemoryChangeType.AREA:
            return area()
        if self is MemoryChangeType.PERSON:
            return person()
