

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PluginRenderStatus(UniversalBaseModel):
    id: str
    stage: str = pydantic.Field()
    """
    One of queued, render, done, error.
    """

    progress: float
    message: str
    error: typing.Optional[str] = None
    duration_sec: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="durationSec"), pydantic.Field(alias="durationSec")
    ] = None
    started_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")
    ] = None
    finished_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
