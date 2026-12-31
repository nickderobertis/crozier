

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QuoteSettlementTerms(UniversalBaseModel):
    """
    Lightning settlement parameters baked into a quote.
    """

    method: str
    destination_identity: str = pydantic.Field()
    """
    Lightning node public key (hex) to which payments are routed.
    """

    base_fee_msat: int
    success_fee_msat: int
    max_base_invoice_expiry_secs: int
    max_success_hold_expiry_secs: int
    min_final_cltv_expiry: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
