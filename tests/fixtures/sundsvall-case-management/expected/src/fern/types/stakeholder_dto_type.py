

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StakeholderDtoType(enum.StrEnum):
    """
    The type of stakeholder
    """

    PERSON = "PERSON"
    ORGANIZATION = "ORGANIZATION"

    def visit(self, person: typing.Callable[[], T_Result], organization: typing.Callable[[], T_Result]) -> T_Result:
        if self is StakeholderDtoType.PERSON:
            return person()
        if self is StakeholderDtoType.ORGANIZATION:
            return organization()
