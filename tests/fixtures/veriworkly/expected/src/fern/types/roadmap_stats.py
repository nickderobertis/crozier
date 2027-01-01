

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RoadmapStats(UniversalBaseModel):
    total_features: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalFeatures"), pydantic.Field(alias="totalFeatures")
    ] = None
    todo: typing.Optional[int] = None
    in_progress: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="inProgress"), pydantic.Field(alias="inProgress")
    ] = None
    done: typing.Optional[int] = None
    completion_rate: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="completionRate"), pydantic.Field(alias="completionRate")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
