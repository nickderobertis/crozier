

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BrainPageTimeline(UniversalBaseModel):
    audience_scope: str
    author_uid: typing.Optional[str] = None
    date: str
    detail: typing.Optional[str] = None
    event_object_slug: typing.Optional[str] = None
    id: str
    provenance: typing.Optional[str] = None
    summary: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
