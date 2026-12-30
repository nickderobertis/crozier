

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoGoogleVideoClipInfo(UniversalBaseModel):
    """
    YT app video information. (go/yt-create-vsi-data)
    """

    app_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appVersion"),
        pydantic.Field(alias="appVersion", description="YT app version (ie. YT Create app version)."),
    ] = None
    """
    YT app version (ie. YT Create app version).
    """

    asset_logging_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="assetLoggingId"),
        pydantic.Field(alias="assetLoggingId", description="List of YT media asset logging ids."),
    ] = None
    """
    List of YT media asset logging ids.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
