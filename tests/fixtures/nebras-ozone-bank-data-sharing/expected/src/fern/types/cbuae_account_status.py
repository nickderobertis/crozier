

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeAccountStatus(enum.StrEnum):
    """
    Specifies the status of account resource in code form.

    * Active: The account exist and is in an active state.

    * Inactive: The account is deemed not active by the LFI. Please refer to the
      [CBUAE Website](https://rulebook.centralbank.ae/en/rulebook/dormant-accounts-regulation)
      for qualification of Inactive status.

    * Dormant: Please refer to the [CBUAE Website](https://rulebook.centralbank.ae/en/rulebook/dormant-accounts-regulation)
      for the definition of Dormant status.

    * Unclaimed: Please refer to the [CBUAE Website](https://rulebook.centralbank.ae/en/rulebook/dormant-accounts-regulation)
      for the definition of Unclaimed status.

    * Deceased: The account holder has passed away.

    * Suspended: The account has been temporarily deactivated by the LFI for reasons such as
      suspicious activities or non-compliance with regulations. The account holder might
      be unable to access funds or perform transactions until the bank's requirements
      are met, and the suspension is lifted.

    * Closed: The account is closed
    """

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    DORMANT = "Dormant"
    UNCLAIMED = "Unclaimed"
    DECEASED = "Deceased"
    SUSPENDED = "Suspended"
    CLOSED = "Closed"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        inactive: typing.Callable[[], T_Result],
        dormant: typing.Callable[[], T_Result],
        unclaimed: typing.Callable[[], T_Result],
        deceased: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
        closed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CbuaeAccountStatus.ACTIVE:
            return active()
        if self is CbuaeAccountStatus.INACTIVE:
            return inactive()
        if self is CbuaeAccountStatus.DORMANT:
            return dormant()
        if self is CbuaeAccountStatus.UNCLAIMED:
            return unclaimed()
        if self is CbuaeAccountStatus.DECEASED:
            return deceased()
        if self is CbuaeAccountStatus.SUSPENDED:
            return suspended()
        if self is CbuaeAccountStatus.CLOSED:
            return closed()
