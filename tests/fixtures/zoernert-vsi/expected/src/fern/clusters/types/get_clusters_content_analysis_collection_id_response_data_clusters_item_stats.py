

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetClustersContentAnalysisCollectionIdResponseDataClustersItemStats(UniversalBaseModel):
    size: typing.Optional[int] = None
    cohesion: typing.Optional[float] = None
    avg_distance_from_centroid: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="avgDistanceFromCentroid"),
        pydantic.Field(alias="avgDistanceFromCentroid"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
