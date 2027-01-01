

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrackerArtifactRequirements(UniversalBaseModel):
    allowed_image_hosts: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="allowedImageHosts"),
        pydantic.Field(alias="allowedImageHosts"),
    ] = None
    bd_info: typing_extensions.Annotated[bool, FieldMetadata(alias="bdInfo"), pydantic.Field(alias="bdInfo")]
    description: bool
    dvd_menu_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="dvdMenuCount"), pydantic.Field(alias="dvdMenuCount")
    ]
    image_hosting: typing_extensions.Annotated[
        bool, FieldMetadata(alias="imageHosting"), pydantic.Field(alias="imageHosting")
    ]
    media_info: typing_extensions.Annotated[bool, FieldMetadata(alias="mediaInfo"), pydantic.Field(alias="mediaInfo")]
    nfo: bool
    screenshot_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="screenshotCount"), pydantic.Field(alias="screenshotCount")
    ]
    torrent: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
