

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProvidedPayment(UniversalBaseModel):
    """
    Pre-provided payment token for local token-settled endpoints. Active payment kinds are `stripe_mpp` and `x402_usdc`. Lightning-priced work uses the signed quote/deal invoice-bundle flow instead of this object.
    """

    kind: str = pydantic.Field()
    """
    Payment method kind.
    """

    token: str = pydantic.Field()
    """
    Opaque payment token issued by the payment backend, for example an x402 payment payload or Stripe Shared Payment Token id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
