

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_protobuf_timestamp import GoogleProtobufTimestamp
from .news_v1news_view_count import NewsV1NewsViewCount


class NewsV1News(UniversalBaseModel):
    id: typing.Optional[str] = None
    title: typing.Optional[str] = None
    content: typing.Optional[str] = None
    preview: typing.Optional[str] = None
    view_count: typing.Optional[NewsV1NewsViewCount] = None
    created_at: typing.Optional[GoogleProtobufTimestamp] = None
    created_by: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
