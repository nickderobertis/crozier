

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .receipt_settlement_leg_state import ReceiptSettlementLegState


class ReceiptSettlementLeg(UniversalBaseModel):
    """
    Per-leg payment state captured inside a receipt.
    """

    amount_msat: int
    invoice_hash: str
    payment_hash: str
    state: ReceiptSettlementLegState

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
