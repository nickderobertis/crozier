

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BrainPageFact(UniversalBaseModel):
    audience_scope: str
    author_uid: typing.Optional[str] = None
    claim: str
    confidence: typing.Optional[float] = None
    expired_at: typing.Optional[str] = None
    holder: typing.Optional[str] = None
    id: str
    kind: typing.Optional[str] = None
    notability: typing.Optional[str] = None
    provenance: typing.Optional[str] = None
    superseded_by: typing.Optional[str] = None
    valid_from: typing.Optional[str] = None
    valid_until: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
