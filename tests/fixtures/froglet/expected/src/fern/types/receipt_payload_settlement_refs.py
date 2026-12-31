

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .receipt_settlement_leg import ReceiptSettlementLeg


class ReceiptPayloadSettlementRefs(UniversalBaseModel):
    """
    Settlement method and per-leg state at receipt issuance time.
    """

    method: typing.Optional[str] = None
    bundle_hash: typing.Optional[str] = None
    destination_identity: typing.Optional[str] = None
    base_fee: typing.Optional[ReceiptSettlementLeg] = None
    success_fee: typing.Optional[ReceiptSettlementLeg] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
