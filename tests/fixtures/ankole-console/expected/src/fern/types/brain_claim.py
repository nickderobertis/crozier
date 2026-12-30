

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_claim_claim_type import BrainClaimClaimType


class BrainClaim(UniversalBaseModel):
    active: typing.Optional[bool] = None
    audience_scope: str
    author_uid: typing.Optional[str] = None
    claim: str
    claim_type: BrainClaimClaimType
    confidence: typing.Optional[float] = None
    created_at: str
    expired_at: typing.Optional[str] = None
    graded_confidence: typing.Optional[float] = None
    graded_quality: typing.Optional[str] = None
    holder: typing.Optional[str] = None
    id: str
    kind: typing.Optional[str] = None
    notability: typing.Optional[str] = None
    object_slug: typing.Optional[str] = None
    provenance: typing.Optional[str] = None
    resolved_at: typing.Optional[str] = None
    resolved_outcome: typing.Optional[bool] = None
    resolved_quality: typing.Optional[str] = None
    signal_gateway_channel_id: typing.Optional[str] = None
    since_date: typing.Optional[str] = None
    superseded_by: typing.Optional[str] = None
    until_date: typing.Optional[str] = None
    valid_from: typing.Optional[str] = None
    valid_until: typing.Optional[str] = None
    weight: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
