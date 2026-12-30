

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .repository_annotations_geo_topic import RepositoryAnnotationsGeoTopic


class RepositoryAnnotationsGeoTopicality(UniversalBaseModel):
    geotopics: typing.Optional[typing.List[RepositoryAnnotationsGeoTopic]] = pydantic.Field(default=None)
    """
    The geotopics are ordered by normalized_score in descending order.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RepositoryAnnotationsGeoTopicality)
