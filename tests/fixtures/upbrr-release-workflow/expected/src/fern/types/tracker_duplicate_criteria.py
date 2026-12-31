

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tracker_provider_id import TrackerProviderId
from .tracker_taxonomy_value import TrackerTaxonomyValue


class TrackerDuplicateCriteria(UniversalBaseModel):
    category: TrackerTaxonomyValue
    codecs: typing.Optional[typing.List[str]] = None
    container: TrackerTaxonomyValue
    date: typing.Optional[str] = None
    episode: typing.Optional[int] = None
    name: typing.Optional[str] = None
    provider_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerProviderId]],
        FieldMetadata(alias="providerIds"),
        pydantic.Field(alias="providerIds"),
    ] = None
    resolution: TrackerTaxonomyValue
    season: typing.Optional[int] = None
    source: TrackerTaxonomyValue
    type: TrackerTaxonomyValue

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
