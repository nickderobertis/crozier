

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class XbSettlementStepType(enum.StrEnum):
    """
    - ON_RAMP : A service that allows for the exchange of fiat currencies for cryptocurrencies. An OnRamp input value will always be fiat and output value crypto asset.
    - VAULT_ACCOUNT : Fireblocks Vault account
    - OFF_RAMP : A service that allows for the exchange of cryptocurrencies for fiat. An OffRamp input value will always be a crypto asset and output value be fiat.
    - FIAT_DESTINATION : Fiat account
    """

    ON_RAMP = "ON_RAMP"
    VAULT_ACCOUNT = "VAULT_ACCOUNT"
    OFF_RAMP = "OFF_RAMP"
    FIAT_DESTINATION = "FIAT_DESTINATION"

    def visit(
        self,
        on_ramp: typing.Callable[[], T_Result],
        vault_account: typing.Callable[[], T_Result],
        off_ramp: typing.Callable[[], T_Result],
        fiat_destination: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is XbSettlementStepType.ON_RAMP:
            return on_ramp()
        if self is XbSettlementStepType.VAULT_ACCOUNT:
            return vault_account()
        if self is XbSettlementStepType.OFF_RAMP:
            return off_ramp()
        if self is XbSettlementStepType.FIAT_DESTINATION:
            return fiat_destination()
