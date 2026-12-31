

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .channel_layout_type import ChannelLayoutType
from .channel_membership_type import ChannelMembershipType
from .channel_migration_mode import ChannelMigrationMode
from .channel_summary import ChannelSummary


class Channel(UniversalBaseModel):
    summary: typing.Optional[ChannelSummary] = pydantic.Field(default=None)
    """
    Contains summary information about the channel, including number of owners, members, guests, and an indicator for members from other tenants. The summary property will only be returned if it is specified in the $select clause of the Get channel method
    """

    membership_type: typing_extensions.Annotated[
        typing.Optional[ChannelMembershipType],
        FieldMetadata(alias="membershipType"),
        pydantic.Field(
            alias="membershipType",
            description="The type of the channel. Can be set during creation and can't be changed. The possible values are: standard, private, unknownFutureValue, shared. The default value is standard. Use the Prefer: include-unknown-enum-members request header to get the following members in this evolvable enum: shared",
        ),
    ] = None
    """
    The type of the channel. Can be set during creation and can't be changed. The possible values are: standard, private, unknownFutureValue, shared. The default value is standard. Use the Prefer: include-unknown-enum-members request header to get the following members in this evolvable enum: shared
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description="Channel name as it will appear to the user in Microsoft Teams. The maximum length is 50 characters",
        ),
    ] = None
    """
    Channel name as it will appear to the user in Microsoft Teams. The maximum length is 50 characters
    """

    is_archived: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isArchived"),
        pydantic.Field(alias="isArchived", description="Indicates whether the channel is archived. Read-only"),
    ] = None
    """
    Indicates whether the channel is archived. Read-only
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    created_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdDateTime"),
        pydantic.Field(alias="createdDateTime", description="Read-only. Timestamp at which the channel was created"),
    ] = None
    """
    Read-only. Timestamp at which the channel was created
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional textual description for the channel
    """

    original_created_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="originalCreatedDateTime"),
        pydantic.Field(
            alias="originalCreatedDateTime",
            description="Timestamp of the original creation time for the channel. The value is null if the channel never entered migration mode",
        ),
    ] = None
    """
    Timestamp of the original creation time for the channel. The value is null if the channel never entered migration mode
    """

    migration_mode: typing_extensions.Annotated[
        typing.Optional[ChannelMigrationMode],
        FieldMetadata(alias="migrationMode"),
        pydantic.Field(
            alias="migrationMode",
            description="Indicates whether a channel is in migration mode. This value is null for channels that never entered migration mode. The possible values are: inProgress, completed, unknownFutureValue",
        ),
    ] = None
    """
    Indicates whether a channel is in migration mode. This value is null for channels that never entered migration mode. The possible values are: inProgress, completed, unknownFutureValue
    """

    web_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webUrl"),
        pydantic.Field(
            alias="webUrl",
            description="A hyperlink that will go to the channel in Microsoft Teams. This is the URL that you get when you right-click a channel in Microsoft Teams and select Get link to channel. This URL should be treated as an opaque blob, and not parsed. Read-only",
        ),
    ] = None
    """
    A hyperlink that will go to the channel in Microsoft Teams. This is the URL that you get when you right-click a channel in Microsoft Teams and select Get link to channel. This URL should be treated as an opaque blob, and not parsed. Read-only
    """

    tenant_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tenantId"),
        pydantic.Field(alias="tenantId", description="The ID of the Microsoft Entra tenant"),
    ] = None
    """
    The ID of the Microsoft Entra tenant
    """

    layout_type: typing_extensions.Annotated[
        typing.Optional[ChannelLayoutType],
        FieldMetadata(alias="layoutType"),
        pydantic.Field(
            alias="layoutType",
            description="The layout type of the channel. It can be set during creation and updated later. The possible values are: post, chat, unknownFutureValue. The default value is post. Channels with the post layout use a traditional post‑reply conversation format, and channels with the chat layout provide a chat‑like threading experience similar to group chats",
        ),
    ] = None
    """
    The layout type of the channel. It can be set during creation and updated later. The possible values are: post, chat, unknownFutureValue. The default value is post. Channels with the post layout use a traditional post‑reply conversation format, and channels with the chat layout provide a chat‑like threading experience similar to group chats
    """

    is_favorite_by_default: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFavoriteByDefault"),
        pydantic.Field(
            alias="isFavoriteByDefault",
            description="Indicates whether the channel should be marked as recommended for all members of the team to show in their channel list. Note: All recommended channels automatically show in the channels list for education and frontline worker users. The property can only be set programmatically via the Create team method. The default value is false",
        ),
    ] = None
    """
    Indicates whether the channel should be marked as recommended for all members of the team to show in their channel list. Note: All recommended channels automatically show in the channels list for education and frontline worker users. The property can only be set programmatically via the Create team method. The default value is false
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The email address for sending messages to the channel. Read-only
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for an entity. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
