

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ResourceCardMetadata_Custom(UniversalBaseModel):
    source: typing.Literal["custom"] = "custom"
    domain: str
    og_title: typing.Optional[str] = None
    og_description: typing.Optional[str] = None
    og_image: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResourceCardMetadata_Ddgs(UniversalBaseModel):
    source: typing.Literal["ddgs"] = "ddgs"
    domain: str
    published_date: typing.Optional[str] = None
    language: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResourceCardMetadata_Openalex(UniversalBaseModel):
    source: typing.Literal["openalex"] = "openalex"
    authors: typing.Optional[typing.List[str]] = None
    journal: typing.Optional[str] = None
    citation_count: typing.Optional[int] = None
    doi: typing.Optional[str] = None
    published_date: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResourceCardMetadata_Youtube(UniversalBaseModel):
    source: typing.Literal["youtube"] = "youtube"
    channel: str
    duration: typing.Optional[str] = None
    view_count: typing.Optional[int] = None
    published_date: typing.Optional[str] = None
    tags: typing.Optional[typing.List[str]] = None
    full_description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ResourceCardMetadata = typing_extensions.Annotated[
    typing.Union[
        ResourceCardMetadata_Custom,
        ResourceCardMetadata_Ddgs,
        ResourceCardMetadata_Openalex,
        ResourceCardMetadata_Youtube,
    ],
    pydantic.Field(discriminator="source"),
]
