

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DataPreferencesZeroRetentionBy(enum.StrEnum):
    """
    Present while Zero data retention is on for the person in the token's context: `organization` while the context's organization keeps it on, which it does until an owner or an admin turns it off, whatever the person chose, so a client shows the person's switch on and not theirs to change there; `person` while only the person's own setting holds it.
    """

    ORGANIZATION = "organization"
    PERSON = "person"

    def visit(self, organization: typing.Callable[[], T_Result], person: typing.Callable[[], T_Result]) -> T_Result:
        if self is DataPreferencesZeroRetentionBy.ORGANIZATION:
            return organization()
        if self is DataPreferencesZeroRetentionBy.PERSON:
            return person()
