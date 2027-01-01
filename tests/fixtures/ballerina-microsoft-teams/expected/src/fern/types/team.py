

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .team_guest_settings import TeamGuestSettings
from .team_member_settings import TeamMemberSettings
from .team_messaging_settings import TeamMessagingSettings
from .team_specialization import TeamSpecialization
from .team_summary import TeamSummary
from .team_visibility import TeamVisibility


class Team(UniversalBaseModel):
    summary: typing.Optional[TeamSummary] = pydantic.Field(default=None)
    """
    Contains summary information about the team, including number of owners, members, and guests
    """

    guest_settings: typing_extensions.Annotated[
        typing.Optional[TeamGuestSettings],
        FieldMetadata(alias="guestSettings"),
        pydantic.Field(
            alias="guestSettings",
            description="Settings to configure whether guests can create, update, or delete channels in the team",
        ),
    ] = None
    """
    Settings to configure whether guests can create, update, or delete channels in the team
    """

    visibility: typing.Optional[TeamVisibility] = pydantic.Field(default=None)
    """
    The visibility of the group and team. Defaults to Public
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="The name of the team"),
    ] = None
    """
    The name of the team
    """

    is_archived: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isArchived"),
        pydantic.Field(alias="isArchived", description="Whether this team is in read-only mode"),
    ] = None
    """
    Whether this team is in read-only mode
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    first_channel_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstChannelName"),
        pydantic.Field(
            alias="firstChannelName",
            description="The name of the first channel in the team. This is an optional property, only used during team creation and isn't returned in methods to get and list teams",
        ),
    ] = None
    """
    The name of the first channel in the team. This is an optional property, only used during team creation and isn't returned in methods to get and list teams
    """

    created_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdDateTime"),
        pydantic.Field(alias="createdDateTime", description="Timestamp at which the team was created"),
    ] = None
    """
    Timestamp at which the team was created
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    An optional description for the team. Maximum length: 1,024 characters
    """

    classification: typing.Optional[str] = pydantic.Field(default=None)
    """
    An optional label. Typically describes the data or business sensitivity of the team. Must match one of a preconfigured set in the tenant's directory
    """

    internal_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="internalId"),
        pydantic.Field(
            alias="internalId",
            description="A unique ID for the team that was used in a few places such as the audit log/Office 365 Management Activity API",
        ),
    ] = None
    """
    A unique ID for the team that was used in a few places such as the audit log/Office 365 Management Activity API
    """

    messaging_settings: typing_extensions.Annotated[
        typing.Optional[TeamMessagingSettings],
        FieldMetadata(alias="messagingSettings"),
        pydantic.Field(
            alias="messagingSettings", description="Settings to configure messaging and mentions in the team"
        ),
    ] = None
    """
    Settings to configure messaging and mentions in the team
    """

    fun_settings: typing_extensions.Annotated[
        typing.Optional["TeamFunSettings"],
        FieldMetadata(alias="funSettings"),
        pydantic.Field(
            alias="funSettings", description="Settings to configure use of Giphy, memes, and stickers in the team"
        ),
    ] = None
    """
    Settings to configure use of Giphy, memes, and stickers in the team
    """

    web_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webUrl"),
        pydantic.Field(
            alias="webUrl",
            description="A hyperlink that goes to the team in the Microsoft Teams client. You get this URL when you right-click a team in the Microsoft Teams client and select Get link to team. This URL should be treated as an opaque blob, and not parsed",
        ),
    ] = None
    """
    A hyperlink that goes to the team in the Microsoft Teams client. You get this URL when you right-click a team in the Microsoft Teams client and select Get link to team. This URL should be treated as an opaque blob, and not parsed
    """

    tenant_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tenantId"),
        pydantic.Field(alias="tenantId", description="The ID of the Microsoft Entra tenant"),
    ] = None
    """
    The ID of the Microsoft Entra tenant
    """

    specialization: typing.Optional[TeamSpecialization] = pydantic.Field(default=None)
    """
    Optional. Indicates whether the team is intended for a particular use case. Each team specialization has access to unique behaviors and experiences targeted to its use case
    """

    member_settings: typing_extensions.Annotated[
        typing.Optional[TeamMemberSettings],
        FieldMetadata(alias="memberSettings"),
        pydantic.Field(
            alias="memberSettings",
            description="Settings to configure whether members can perform certain actions, for example, create channels and add bots, in the team",
        ),
    ] = None
    """
    Settings to configure whether members can perform certain actions, for example, create channels and add bots, in the team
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


from .team_fun_settings import TeamFunSettings

update_forward_refs(Team, TeamFunSettings=TeamFunSettings)
