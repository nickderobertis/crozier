

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetRuntimeWalletBalanceResponse(UniversalBaseModel):
    backend: str
    mode: str
    balance_known: bool
    balance_sats: typing.Optional[int] = pydantic.Field(default=None)
    """
    Present when `balance_known` is true.
    """

    accepted_payment_methods: typing.List[str]
    reservations: bool
    receipts: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
