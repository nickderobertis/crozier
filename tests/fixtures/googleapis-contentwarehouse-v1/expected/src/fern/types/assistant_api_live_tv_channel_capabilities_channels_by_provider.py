

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_live_tv_channel_capabilities_channels_by_provider_provider_type import (
    AssistantApiLiveTvChannelCapabilitiesChannelsByProviderProviderType,
)
from .assistant_api_live_tv_channel_capabilities_live_tv_channel import (
    AssistantApiLiveTvChannelCapabilitiesLiveTvChannel,
)


class AssistantApiLiveTvChannelCapabilitiesChannelsByProvider(UniversalBaseModel):
    channels: typing.Optional[typing.List[AssistantApiLiveTvChannelCapabilitiesLiveTvChannel]] = pydantic.Field(
        default=None
    )
    """
    A list of channels provided by this input. Keep the performance impact in mind when the number/size of the channels is large. When there are too many channels, consider stripping out some data.
    """

    input_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inputId"),
        pydantic.Field(
            alias="inputId",
            description="An identifier to identify the input source. For example for TIF based channels, this will be the TIF input ID to differentiate different tuner apps. See https://source.android.com/devices/tv",
        ),
    ] = None
    """
    An identifier to identify the input source. For example for TIF based channels, this will be the TIF input ID to differentiate different tuner apps. See https://source.android.com/devices/tv
    """

    provider_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiLiveTvChannelCapabilitiesChannelsByProviderProviderType],
        FieldMetadata(alias="providerType"),
        pydantic.Field(alias="providerType", description="Type of provider who provides this channel input."),
    ] = None
    """
    Type of provider who provides this channel input.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
