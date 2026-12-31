

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invoice_bundle_leg import InvoiceBundleLeg


class InvoiceBundlePayload(UniversalBaseModel):
    """
    Payload inside an `invoice_bundle` SignedArtifact. Contains two Lightning hold invoices — `base_fee` (unconditional) and `success_fee` (released only on success).
    """

    provider_id: str
    requester_id: str
    quote_hash: str
    deal_hash: str
    expires_at: int
    destination_identity: str
    base_fee: InvoiceBundleLeg
    success_fee: InvoiceBundleLeg
    min_final_cltv_expiry: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
