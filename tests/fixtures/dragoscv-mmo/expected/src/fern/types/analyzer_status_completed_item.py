

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .analyze_category import AnalyzeCategory


class AnalyzerStatusCompletedItem(UniversalBaseModel):
    id: str
    track_id: typing_extensions.Annotated[int, FieldMetadata(alias="trackId"), pydantic.Field(alias="trackId")]
    stage: str
    error: typing.Optional[str] = None
    started_at: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ] = None
    finished_at: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ] = None
    category: typing.Optional[AnalyzeCategory] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
