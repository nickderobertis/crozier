

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateCustomerVirtualAccountFundingSourceType(enum.StrEnum):
    """
    Type of funding source. Must be set to "virtual" for VAN creation.
    """

    VIRTUAL = "virtual"

    def visit(self, virtual: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateCustomerVirtualAccountFundingSourceType.VIRTUAL:
            return virtual()
