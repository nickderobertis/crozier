

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .roadmap_feature_detail import RoadmapFeatureDetail


class RoadmapFeatureResponse(UniversalBaseModel):
    success: bool
    message: str
    data: RoadmapFeatureDetail

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
