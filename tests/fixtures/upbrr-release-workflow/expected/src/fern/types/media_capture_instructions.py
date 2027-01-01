

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .screenshot_purpose import ScreenshotPurpose
from .screenshot_selection import ScreenshotSelection


class MediaCaptureInstructions(UniversalBaseModel):
    capture_dvd_menus: typing_extensions.Annotated[
        bool, FieldMetadata(alias="captureDvdMenus"), pydantic.Field(alias="captureDvdMenus")
    ]
    manual_frames: typing_extensions.Annotated[
        typing.Optional[typing.List[int]], FieldMetadata(alias="manualFrames"), pydantic.Field(alias="manualFrames")
    ] = None
    max_dvd_menu_items: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxDvdMenuItems"), pydantic.Field(alias="maxDvdMenuItems")
    ] = None
    purpose: ScreenshotPurpose
    screenshot_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="screenshotCount"), pydantic.Field(alias="screenshotCount")
    ]
    selections: typing.Optional[typing.List[ScreenshotSelection]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
