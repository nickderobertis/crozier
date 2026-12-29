

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FourHundredTwentyTwoDetailsItemUserNotFoundDescription(enum.StrEnum):
    ACCOUNT_FOR_THIS_PARTNER_ID_DOES_NOT_EXIST = "Account for this Partner ID does not exist."

    def visit(self, account_for_this_partner_id_does_not_exist: typing.Callable[[], T_Result]) -> T_Result:
        if self is FourHundredTwentyTwoDetailsItemUserNotFoundDescription.ACCOUNT_FOR_THIS_PARTNER_ID_DOES_NOT_EXIST:
            return account_for_this_partner_id_does_not_exist()
