

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ChannelIdentity(UniversalBaseModel):
    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    team_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="teamId"),
        pydantic.Field(alias="teamId", description="The identity of the team in which the message was posted"),
    ] = None
    """
    The identity of the team in which the message was posted
    """

    channel_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="channelId"),
        pydantic.Field(alias="channelId", description="The identity of the channel in which the message was posted"),
    ] = None
    """
    The identity of the channel in which the message was posted
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
