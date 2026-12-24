

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetClustersAnalyticsOverlapsResponseDataOverlapsItem(UniversalBaseModel):
    cluster1: typing.Optional[typing.Dict[str, typing.Any]] = None
    cluster2: typing.Optional[typing.Dict[str, typing.Any]] = None
    similarity: typing.Optional[float] = None
    overlap_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="overlapType"), pydantic.Field(alias="overlapType")
    ] = None
    recommendations: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
