

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UsernameAvailabilityReason(enum.StrEnum):
    """
    Present only when `available` is `false`.
    """

    TOO_SHORT = "too_short"
    TOO_LONG = "too_long"
    INVALID_CHARACTERS = "invalid_characters"
    RESERVED = "reserved"
    TAKEN = "taken"

    def visit(
        self,
        too_short: typing.Callable[[], T_Result],
        too_long: typing.Callable[[], T_Result],
        invalid_characters: typing.Callable[[], T_Result],
        reserved: typing.Callable[[], T_Result],
        taken: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UsernameAvailabilityReason.TOO_SHORT:
            return too_short()
        if self is UsernameAvailabilityReason.TOO_LONG:
            return too_long()
        if self is UsernameAvailabilityReason.INVALID_CHARACTERS:
            return invalid_characters()
        if self is UsernameAvailabilityReason.RESERVED:
            return reserved()
        if self is UsernameAvailabilityReason.TAKEN:
            return taken()
