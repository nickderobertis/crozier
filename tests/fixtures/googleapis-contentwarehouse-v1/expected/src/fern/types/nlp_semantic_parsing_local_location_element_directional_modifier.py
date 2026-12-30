

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalLocationElementDirectionalModifier(enum.StrEnum):
    """
    Set only when type is DIRECTIONAL_MODIFIER.
    """

    NORTH = "NORTH"
    SOUTH = "SOUTH"
    EAST = "EAST"
    WEST = "WEST"
    NORTHEAST = "NORTHEAST"
    SOUTHEAST = "SOUTHEAST"
    NORTHWEST = "NORTHWEST"
    SOUTHWEST = "SOUTHWEST"
    DOWNTOWN = "DOWNTOWN"
    INBOUND = "INBOUND"
    UPTOWN = "UPTOWN"
    OUTBOUND = "OUTBOUND"
    CLOCKWISE = "CLOCKWISE"
    COUNTERCLOCKWISE = "COUNTERCLOCKWISE"

    def visit(
        self,
        north: typing.Callable[[], T_Result],
        south: typing.Callable[[], T_Result],
        east: typing.Callable[[], T_Result],
        west: typing.Callable[[], T_Result],
        northeast: typing.Callable[[], T_Result],
        southeast: typing.Callable[[], T_Result],
        northwest: typing.Callable[[], T_Result],
        southwest: typing.Callable[[], T_Result],
        downtown: typing.Callable[[], T_Result],
        inbound: typing.Callable[[], T_Result],
        uptown: typing.Callable[[], T_Result],
        outbound: typing.Callable[[], T_Result],
        clockwise: typing.Callable[[], T_Result],
        counterclockwise: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.NORTH:
            return north()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.SOUTH:
            return south()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.EAST:
            return east()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.WEST:
            return west()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.NORTHEAST:
            return northeast()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.SOUTHEAST:
            return southeast()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.NORTHWEST:
            return northwest()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.SOUTHWEST:
            return southwest()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.DOWNTOWN:
            return downtown()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.INBOUND:
            return inbound()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.UPTOWN:
            return uptown()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.OUTBOUND:
            return outbound()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.CLOCKWISE:
            return clockwise()
        if self is NlpSemanticParsingLocalLocationElementDirectionalModifier.COUNTERCLOCKWISE:
            return counterclockwise()
