

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .offer_payload_execution_profile import OfferPayloadExecutionProfile
from .offer_payload_price_schedule import OfferPayloadPriceSchedule


class OfferPayload(UniversalBaseModel):
    """
    Payload inside an `offer` SignedArtifact. Describes a priced execution offer that requesters can reference when creating quotes.
    """

    provider_id: str
    offer_id: str
    descriptor_hash: str
    expires_at: typing.Optional[int] = None
    offer_kind: str
    settlement_method: str
    quote_ttl_secs: int
    execution_profile: OfferPayloadExecutionProfile = pydantic.Field()
    """
    Resource limits and runtime constraints for this offer.
    """

    price_schedule: OfferPayloadPriceSchedule
    terms_hash: typing.Optional[str] = None
    confidential_profile_hash: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
