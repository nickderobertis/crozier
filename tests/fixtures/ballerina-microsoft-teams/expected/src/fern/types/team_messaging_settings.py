

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TeamMessagingSettings(UniversalBaseModel):
    allow_user_delete_messages: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowUserDeleteMessages"),
        pydantic.Field(alias="allowUserDeleteMessages", description="If set to true, users can delete their messages"),
    ] = None
    """
    If set to true, users can delete their messages
    """

    allow_team_mentions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowTeamMentions"),
        pydantic.Field(alias="allowTeamMentions", description="If set to true, @team mentions are allowed"),
    ] = None
    """
    If set to true, @team mentions are allowed
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    allow_channel_mentions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowChannelMentions"),
        pydantic.Field(alias="allowChannelMentions", description="If set to true, @channel mentions are allowed"),
    ] = None
    """
    If set to true, @channel mentions are allowed
    """

    allow_owner_delete_messages: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowOwnerDeleteMessages"),
        pydantic.Field(alias="allowOwnerDeleteMessages", description="If set to true, owners can delete any message"),
    ] = None
    """
    If set to true, owners can delete any message
    """

    allow_user_edit_messages: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowUserEditMessages"),
        pydantic.Field(alias="allowUserEditMessages", description="If set to true, users can edit their messages"),
    ] = None
    """
    If set to true, users can edit their messages
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
