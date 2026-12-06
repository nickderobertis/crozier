

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VoiceIdsSharedOne(enum.StrEnum):
    ALLOY = "alloy"
    ASH = "ash"
    BALLAD = "ballad"
    CORAL = "coral"
    ECHO = "echo"
    FABLE = "fable"
    ONYX = "onyx"
    NOVA = "nova"
    SAGE = "sage"
    SHIMMER = "shimmer"
    VERSE = "verse"

    def visit(
        self,
        alloy: typing.Callable[[], T_Result],
        ash: typing.Callable[[], T_Result],
        ballad: typing.Callable[[], T_Result],
        coral: typing.Callable[[], T_Result],
        echo: typing.Callable[[], T_Result],
        fable: typing.Callable[[], T_Result],
        onyx: typing.Callable[[], T_Result],
        nova: typing.Callable[[], T_Result],
        sage: typing.Callable[[], T_Result],
        shimmer: typing.Callable[[], T_Result],
        verse: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VoiceIdsSharedOne.ALLOY:
            return alloy()
        if self is VoiceIdsSharedOne.ASH:
            return ash()
        if self is VoiceIdsSharedOne.BALLAD:
            return ballad()
        if self is VoiceIdsSharedOne.CORAL:
            return coral()
        if self is VoiceIdsSharedOne.ECHO:
            return echo()
        if self is VoiceIdsSharedOne.FABLE:
            return fable()
        if self is VoiceIdsSharedOne.ONYX:
            return onyx()
        if self is VoiceIdsSharedOne.NOVA:
            return nova()
        if self is VoiceIdsSharedOne.SAGE:
            return sage()
        if self is VoiceIdsSharedOne.SHIMMER:
            return shimmer()
        if self is VoiceIdsSharedOne.VERSE:
            return verse()
