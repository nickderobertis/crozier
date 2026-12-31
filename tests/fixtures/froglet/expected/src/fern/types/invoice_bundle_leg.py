

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invoice_bundle_leg_state import InvoiceBundleLegState


class InvoiceBundleLeg(UniversalBaseModel):
    """
    A single Lightning hold invoice inside an invoice bundle.
    """

    amount_msat: int
    invoice_bolt11: str = pydantic.Field()
    """
    BOLT-11 encoded Lightning invoice string.
    """

    invoice_hash: str
    payment_hash: str
    state: InvoiceBundleLegState

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
