

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiLiveTvChannelCapabilitiesLiveTvChannel(UniversalBaseModel):
    channel_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="channelId"),
        pydantic.Field(alias="channelId", description="Unique channel identifier."),
    ] = None
    """
    Unique channel identifier.
    """

    channel_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="channelName"),
        pydantic.Field(alias="channelName", description="A list of channel names and synonyms."),
    ] = None
    """
    A list of channel names and synonyms.
    """

    channel_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="channelNumber"),
        pydantic.Field(alias="channelNumber", description="Channel number displayed to user. Optional."),
    ] = None
    """
    Channel number displayed to user. Optional.
    """

    deeplink: typing.Optional[str] = pydantic.Field(default=None)
    """
    A deep link into the Live player app that tunes to this channel.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    KG mid of the channel if it exists in KG.
    """

    network_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="networkMid"),
        pydantic.Field(alias="networkMid", description="Network KG mid of the channel if it exists in KG"),
    ] = None
    """
    Network KG mid of the channel if it exists in KG
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
