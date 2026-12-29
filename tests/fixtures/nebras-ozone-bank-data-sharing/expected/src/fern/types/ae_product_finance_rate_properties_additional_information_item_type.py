

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductFinanceRatePropertiesAdditionalInformationItemType(enum.StrEnum):
    """
    The type of additional information.
    """

    OTHER = "Other"

    def visit(self, other: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeProductFinanceRatePropertiesAdditionalInformationItemType.OTHER:
            return other()
