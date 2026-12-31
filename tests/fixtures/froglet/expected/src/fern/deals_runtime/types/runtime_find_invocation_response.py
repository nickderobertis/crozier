

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.requester_deal_record import RequesterDealRecord
from ...types.signed_artifact import SignedArtifact


class RuntimeFindInvocationResponse(UniversalBaseModel):
    provider_id: str
    provider_url: str
    quote: SignedArtifact
    deal: RequesterDealRecord
    payment_intent_path: typing.Optional[str] = None
    payment_intent: typing.Optional[typing.Any] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
