

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CardDetails(UniversalBaseModel):
    """
    **Never send raw card numbers to VaultPay.** Use VaultPay.js to tokenize
    card details client-side and pass the resulting token here.
    """

    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    Tokenized card (from VaultPay.js)
    """

    exp_month: typing.Optional[int] = None
    exp_year: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
