

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyRuleDstAddressType(enum.StrEnum):
    """
    Defines whether the destination to which you are sending funds must be whitelisted, to allow one-time transfers to non-whitelisted external addresses, or both.
    By default, you can only transfer to an external address after it’s whitelisted.
      * WHITELISTED - Can only be sent to whitelisted addresses.
      * ONE_TIME - Can only be sent to non-whitelisted external addresses.
      * "*" - can be sent to whitelisted addresses or non-whitelisted external
    """

    WHITELISTED = "WHITELISTED"
    ONE_TIME = "ONE_TIME"
    ALL = "*"

    def visit(
        self,
        whitelisted: typing.Callable[[], T_Result],
        one_time: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PolicyRuleDstAddressType.WHITELISTED:
            return whitelisted()
        if self is PolicyRuleDstAddressType.ONE_TIME:
            return one_time()
        if self is PolicyRuleDstAddressType.ALL:
            return all_()
