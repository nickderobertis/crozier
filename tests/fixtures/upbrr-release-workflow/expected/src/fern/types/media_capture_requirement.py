

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .screenshot_purpose import ScreenshotPurpose
from .tracker_id import TrackerId


class MediaCaptureRequirement(UniversalBaseModel):
    dvd_menu_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="dvdMenuCount"), pydantic.Field(alias="dvdMenuCount")
    ]
    purpose: ScreenshotPurpose
    screenshot_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="screenshotCount"), pydantic.Field(alias="screenshotCount")
    ]
    tracker_id: typing_extensions.Annotated[
        TrackerId, FieldMetadata(alias="trackerId"), pydantic.Field(alias="trackerId")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
