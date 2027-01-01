

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .roadmap_feature import RoadmapFeature
from .roadmap_feature_detail_interactions_item import RoadmapFeatureDetailInteractionsItem


class RoadmapFeatureDetail(RoadmapFeature):
    full_description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fullDescription"), pydantic.Field(alias="fullDescription")
    ] = None
    why_it_matters: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="whyItMatters"), pydantic.Field(alias="whyItMatters")
    ] = None
    details: typing.Optional[typing.Dict[str, typing.Any]] = None
    interactions: typing.Optional[typing.List[RoadmapFeatureDetailInteractionsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
