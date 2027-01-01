

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tracker_taxonomy_value import TrackerTaxonomyValue


class TrackerTaxonomy(UniversalBaseModel):
    category: TrackerTaxonomyValue
    codec: TrackerTaxonomyValue
    container: TrackerTaxonomyValue
    resolution: TrackerTaxonomyValue
    source: TrackerTaxonomyValue
    type: TrackerTaxonomyValue

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
