

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsMediaYouTubeDeeplinkInfo(UniversalBaseModel):
    """
    Provide the deeplink information specific to YouTube PMAs. Next ID: 3
    """

    click_tracking_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clickTrackingId"),
        pydantic.Field(
            alias="clickTrackingId",
            description="See go/yt-clicktracking. Serialized youtube.api.innertube.InnerTubeClickTrackingProto.",
        ),
    ] = None
    """
    See go/yt-clicktracking. Serialized youtube.api.innertube.InnerTubeClickTrackingProto.
    """

    uploader_channel_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="uploaderChannelId"),
        pydantic.Field(
            alias="uploaderChannelId",
            description="For YouTube Channels, by default the deeplink is set to be the playlist of all uploads from the channel. This field is used for YouTube in-app browse when we need the YouTube channel's main page url. We will use the uploader_channel_id to construct the needed channel deeplink.",
        ),
    ] = None
    """
    For YouTube Channels, by default the deeplink is set to be the playlist of all uploads from the channel. This field is used for YouTube in-app browse when we need the YouTube channel's main page url. We will use the uploader_channel_id to construct the needed channel deeplink.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
