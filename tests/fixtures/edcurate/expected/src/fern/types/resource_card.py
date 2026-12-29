

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .resource_card_metadata import ResourceCardMetadata
from .resource_card_source import ResourceCardSource
from .resource_card_type import ResourceCardType


class ResourceCard(UniversalBaseModel):
    """
    Normalised resource card returned by all providers.
    """

    title: str
    url: str
    source: ResourceCardSource
    type: ResourceCardType
    snippet: str
    thumbnail_url: typing.Optional[str] = None
    metadata: ResourceCardMetadata
    relevance_score: typing.Optional[float] = None
    relevance_reason: typing.Optional[str] = None
    verdict: typing.Optional[str] = pydantic.Field(default=None)
    """
    use_it | adapt_it | skip_it
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
