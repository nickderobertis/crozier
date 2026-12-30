

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_live_tv_channel_capabilities_channels_by_provider import (
    AssistantApiLiveTvChannelCapabilitiesChannelsByProvider,
)


class AssistantApiLiveTvChannelCapabilities(UniversalBaseModel):
    channels_by_provider: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiLiveTvChannelCapabilitiesChannelsByProvider]],
        FieldMetadata(alias="channelsByProvider"),
        pydantic.Field(
            alias="channelsByProvider",
            description="A list of channel providers each of which provides a list of its channels.",
        ),
    ] = None
    """
    A list of channel providers each of which provides a list of its channels.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
