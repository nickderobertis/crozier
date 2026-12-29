

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AePartyIdentityResidentialAddressClaimAddressType(enum.StrEnum):
    """
    The type of address. Omitted if type not held.
    """

    RESIDENTIAL = "Residential"

    def visit(self, residential: typing.Callable[[], T_Result]) -> T_Result:
        if self is AePartyIdentityResidentialAddressClaimAddressType.RESIDENTIAL:
            return residential()
