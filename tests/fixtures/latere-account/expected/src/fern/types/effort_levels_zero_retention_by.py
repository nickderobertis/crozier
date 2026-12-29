

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EffortLevelsZeroRetentionBy(enum.StrEnum):
    """
    Present while `zero_retention` is `true`: who holds it on. `organization` while the context's organization keeps it on, whether or not the caller turned on their own; the caller cannot turn it off for themselves there. `person` while only the caller's own setting holds it.
    """

    ORGANIZATION = "organization"
    PERSON = "person"

    def visit(self, organization: typing.Callable[[], T_Result], person: typing.Callable[[], T_Result]) -> T_Result:
        if self is EffortLevelsZeroRetentionBy.ORGANIZATION:
            return organization()
        if self is EffortLevelsZeroRetentionBy.PERSON:
            return person()
