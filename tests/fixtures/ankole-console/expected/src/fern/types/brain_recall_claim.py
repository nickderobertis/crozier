

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BrainRecallClaim(UniversalBaseModel):
    audience_scope: str
    claim: str
    claim_type: str
    confidence: typing.Optional[float] = None
    holder: typing.Optional[str] = None
    id: str
    kind: typing.Optional[str] = None
    notability: typing.Optional[str] = None
    object_slug: typing.Optional[str] = None
    provenance: typing.Optional[str] = None
    signal_gateway_channel_id: typing.Optional[str] = None
    since_date: typing.Optional[str] = None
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
