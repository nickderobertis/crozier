

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExecutingUserType(enum.StrEnum):
    """
    ## Executing user types:
    * `AD_USER` - Active Directory user
    * `PARTY_ID` - Party identifier (UUID)
    """

    AD_USER = "AD_USER"
    PARTY_ID = "PARTY_ID"

    def visit(self, ad_user: typing.Callable[[], T_Result], party_id: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExecutingUserType.AD_USER:
            return ad_user()
        if self is ExecutingUserType.PARTY_ID:
            return party_id()
