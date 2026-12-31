

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .screenshot_selection import ScreenshotSelection


class MediaDiscPlan(UniversalBaseModel):
    disc_id: typing_extensions.Annotated[str, FieldMetadata(alias="discId"), pydantic.Field(alias="discId")]
    disc_name: typing_extensions.Annotated[str, FieldMetadata(alias="discName"), pydantic.Field(alias="discName")]
    duration_seconds: typing_extensions.Annotated[
        float, FieldMetadata(alias="durationSeconds"), pydantic.Field(alias="durationSeconds")
    ]
    frame_rate: typing_extensions.Annotated[float, FieldMetadata(alias="frameRate"), pydantic.Field(alias="frameRate")]
    suggested_selections: typing_extensions.Annotated[
        typing.Optional[typing.List[ScreenshotSelection]],
        FieldMetadata(alias="suggestedSelections"),
        pydantic.Field(alias="suggestedSelections"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
