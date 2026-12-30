

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserMusicOnHold(enum.StrEnum):
    """
    ~
    """

    DEFAULT = "DEFAULT"
    SILENCE = "SILENCE"
    ALTERNATIVE = "ALTERNATIVE"
    BLUES = "BLUES"
    CELTIC = "CELTIC"
    CLASSICAL = "CLASSICAL"
    COUNTRY = "COUNTRY"
    INSTRUMENTAL = "INSTRUMENTAL"
    JAZZ = "JAZZ"
    NEOPUNK = "NEOPUNK"
    NEW_AGE = "NEW_AGE"
    POP = "POP"
    ROCK = "ROCK"
    SWING = "SWING"
    TECHNO = "TECHNO"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        silence: typing.Callable[[], T_Result],
        alternative: typing.Callable[[], T_Result],
        blues: typing.Callable[[], T_Result],
        celtic: typing.Callable[[], T_Result],
        classical: typing.Callable[[], T_Result],
        country: typing.Callable[[], T_Result],
        instrumental: typing.Callable[[], T_Result],
        jazz: typing.Callable[[], T_Result],
        neopunk: typing.Callable[[], T_Result],
        new_age: typing.Callable[[], T_Result],
        pop: typing.Callable[[], T_Result],
        rock: typing.Callable[[], T_Result],
        swing: typing.Callable[[], T_Result],
        techno: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserMusicOnHold.DEFAULT:
            return default()
        if self is UserMusicOnHold.SILENCE:
            return silence()
        if self is UserMusicOnHold.ALTERNATIVE:
            return alternative()
        if self is UserMusicOnHold.BLUES:
            return blues()
        if self is UserMusicOnHold.CELTIC:
            return celtic()
        if self is UserMusicOnHold.CLASSICAL:
            return classical()
        if self is UserMusicOnHold.COUNTRY:
            return country()
        if self is UserMusicOnHold.INSTRUMENTAL:
            return instrumental()
        if self is UserMusicOnHold.JAZZ:
            return jazz()
        if self is UserMusicOnHold.NEOPUNK:
            return neopunk()
        if self is UserMusicOnHold.NEW_AGE:
            return new_age()
        if self is UserMusicOnHold.POP:
            return pop()
        if self is UserMusicOnHold.ROCK:
            return rock()
        if self is UserMusicOnHold.SWING:
            return swing()
        if self is UserMusicOnHold.TECHNO:
            return techno()
