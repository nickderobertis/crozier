

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MemoryAddType(enum.StrEnum):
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
        if self is MemoryAddType.PREFERENCE:
            return preference()
        if self is MemoryAddType.PROFILE:
            return profile()
        if self is MemoryAddType.TOPIC:
            return topic()
        if self is MemoryAddType.AREA:
            return area()
        if self is MemoryAddType.PERSON:
            return person()
