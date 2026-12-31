

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.channel_layout_type import ChannelLayoutType
from ..types.channel_membership_type import ChannelMembershipType
from ..types.channel_migration_mode import ChannelMigrationMode
from ..types.channel_summary import ChannelSummary
from ..types.chat_message_attachment import ChatMessageAttachment
from ..types.chat_message_channel_identity import ChatMessageChannelIdentity
from ..types.chat_message_event_detail import ChatMessageEventDetail
from ..types.chat_message_from import ChatMessageFrom
from ..types.chat_message_history_item import ChatMessageHistoryItem
from ..types.chat_message_importance import ChatMessageImportance
from ..types.chat_message_mention import ChatMessageMention
from ..types.chat_message_policy_violation import ChatMessagePolicyViolation
from ..types.chat_message_reaction import ChatMessageReaction
from ..types.chat_message_type import ChatMessageType
from ..types.conversation_member import ConversationMember
from ..types.item_body import ItemBody
from ..types.reply_with_quote_request_reply_message import ReplyWithQuoteRequestReplyMessage
from ..types.teams_tab_configuration import TeamsTabConfiguration
from .raw_client import AsyncRawTeamsChannelClient, RawTeamsChannelClient


OMIT = typing.cast(typing.Any, ...)


class TeamsChannelClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTeamsChannelClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTeamsChannelClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTeamsChannelClient
        """
        return self._raw_client

    def list_all_channels(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of channels either in this team or shared with this team (incoming channels).

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_all_channels(
            team_id="teamId",
        )
        """
        _response = self._raw_client.list_all_channels(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def get_all_channel(
        self,
        team_id: str,
        channel_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        List of channels either hosted in or shared with the team (incoming channels).

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_all_channel(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.get_all_channel(
            team_id, channel_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def count_all_channels(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_all_channels(
            team_id="teamId",
        )
        """
        _response = self._raw_client.count_all_channels(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def list_channels(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of channels in this team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_channels(
            team_id="teamId",
        )
        """
        _response = self._raw_client.list_channels(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_channel(
        self,
        team_id: str,
        *,
        summary: typing.Optional[ChannelSummary] = OMIT,
        membership_type: typing.Optional[ChannelMembershipType] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        original_created_date_time: typing.Optional[dt.datetime] = OMIT,
        migration_mode: typing.Optional[ChannelMigrationMode] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        layout_type: typing.Optional[ChannelLayoutType] = OMIT,
        is_favorite_by_default: typing.Optional[bool] = OMIT,
        email: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new channel in a team, as specified in the request body. When you create a channel, the maximum length of the channel's displayName is 50 characters. This is the name that appears to the user in Microsoft Teams. If you're creating a private channel, you can add a maximum of 200 members.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        summary : typing.Optional[ChannelSummary]
            Contains summary information about the channel, including number of owners, members, guests, and an indicator for members from other tenants. The summary property will only be returned if it is specified in the $select clause of the Get channel method

        membership_type : typing.Optional[ChannelMembershipType]
            The type of the channel. Can be set during creation and can't be changed. The possible values are: standard, private, unknownFutureValue, shared. The default value is standard. Use the Prefer: include-unknown-enum-members request header to get the following members in this evolvable enum: shared

        display_name : typing.Optional[str]
            Channel name as it will appear to the user in Microsoft Teams. The maximum length is 50 characters

        is_archived : typing.Optional[bool]
            Indicates whether the channel is archived. Read-only

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the channel was created

        description : typing.Optional[str]
            Optional textual description for the channel

        original_created_date_time : typing.Optional[dt.datetime]
            Timestamp of the original creation time for the channel. The value is null if the channel never entered migration mode

        migration_mode : typing.Optional[ChannelMigrationMode]
            Indicates whether a channel is in migration mode. This value is null for channels that never entered migration mode. The possible values are: inProgress, completed, unknownFutureValue

        web_url : typing.Optional[str]
            A hyperlink that will go to the channel in Microsoft Teams. This is the URL that you get when you right-click a channel in Microsoft Teams and select Get link to channel. This URL should be treated as an opaque blob, and not parsed. Read-only

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        layout_type : typing.Optional[ChannelLayoutType]
            The layout type of the channel. It can be set during creation and updated later. The possible values are: post, chat, unknownFutureValue. The default value is post. Channels with the post layout use a traditional post‑reply conversation format, and channels with the chat layout provide a chat‑like threading experience similar to group chats

        is_favorite_by_default : typing.Optional[bool]
            Indicates whether the channel should be marked as recommended for all members of the team to show in their channel list. Note: All recommended channels automatically show in the channels list for education and frontline worker users. The property can only be set programmatically via the Create team method. The default value is false

        email : typing.Optional[str]
            The email address for sending messages to the channel. Read-only

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_channel(
            team_id="teamId",
        )
        """
        _response = self._raw_client.create_channel(
            team_id,
            summary=summary,
            membership_type=membership_type,
            display_name=display_name,
            is_archived=is_archived,
            odata_type=odata_type,
            created_date_time=created_date_time,
            description=description,
            original_created_date_time=original_created_date_time,
            migration_mode=migration_mode,
            web_url=web_url,
            tenant_id=tenant_id,
            layout_type=layout_type,
            is_favorite_by_default=is_favorite_by_default,
            email=email,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_channel(
        self,
        team_id: str,
        channel_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the properties and relationships of a channel. This method supports federation. Only a user who is a member of the shared channel can retrieve channel information.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.get_channel(
            team_id, channel_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_channel(
        self,
        team_id: str,
        channel_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete the channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_channel(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.delete_channel(
            team_id, channel_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_channel(
        self,
        team_id: str,
        channel_id: str,
        *,
        summary: typing.Optional[ChannelSummary] = OMIT,
        membership_type: typing.Optional[ChannelMembershipType] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        original_created_date_time: typing.Optional[dt.datetime] = OMIT,
        migration_mode: typing.Optional[ChannelMigrationMode] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        layout_type: typing.Optional[ChannelLayoutType] = OMIT,
        is_favorite_by_default: typing.Optional[bool] = OMIT,
        email: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the properties of the specified channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        summary : typing.Optional[ChannelSummary]
            Contains summary information about the channel, including number of owners, members, guests, and an indicator for members from other tenants. The summary property will only be returned if it is specified in the $select clause of the Get channel method

        membership_type : typing.Optional[ChannelMembershipType]
            The type of the channel. Can be set during creation and can't be changed. The possible values are: standard, private, unknownFutureValue, shared. The default value is standard. Use the Prefer: include-unknown-enum-members request header to get the following members in this evolvable enum: shared

        display_name : typing.Optional[str]
            Channel name as it will appear to the user in Microsoft Teams. The maximum length is 50 characters

        is_archived : typing.Optional[bool]
            Indicates whether the channel is archived. Read-only

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the channel was created

        description : typing.Optional[str]
            Optional textual description for the channel

        original_created_date_time : typing.Optional[dt.datetime]
            Timestamp of the original creation time for the channel. The value is null if the channel never entered migration mode

        migration_mode : typing.Optional[ChannelMigrationMode]
            Indicates whether a channel is in migration mode. This value is null for channels that never entered migration mode. The possible values are: inProgress, completed, unknownFutureValue

        web_url : typing.Optional[str]
            A hyperlink that will go to the channel in Microsoft Teams. This is the URL that you get when you right-click a channel in Microsoft Teams and select Get link to channel. This URL should be treated as an opaque blob, and not parsed. Read-only

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        layout_type : typing.Optional[ChannelLayoutType]
            The layout type of the channel. It can be set during creation and updated later. The possible values are: post, chat, unknownFutureValue. The default value is post. Channels with the post layout use a traditional post‑reply conversation format, and channels with the chat layout provide a chat‑like threading experience similar to group chats

        is_favorite_by_default : typing.Optional[bool]
            Indicates whether the channel should be marked as recommended for all members of the team to show in their channel list. Note: All recommended channels automatically show in the channels list for education and frontline worker users. The property can only be set programmatically via the Create team method. The default value is false

        email : typing.Optional[str]
            The email address for sending messages to the channel. Read-only

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_channel(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.update_channel(
            team_id,
            channel_id,
            summary=summary,
            membership_type=membership_type,
            display_name=display_name,
            is_archived=is_archived,
            odata_type=odata_type,
            created_date_time=created_date_time,
            description=description,
            original_created_date_time=original_created_date_time,
            migration_mode=migration_mode,
            web_url=web_url,
            tenant_id=tenant_id,
            layout_type=layout_type,
            is_favorite_by_default=is_favorite_by_default,
            email=email,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def list_channel_all_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a list of all members in a channel. This API supports all channel types, including shared channels. For shared channels, the response includes:

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_channel_all_members(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.list_channel_all_members(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_channel_all_member(
        self,
        team_id: str,
        channel_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_channel_all_member(
            team_id="teamId",
            channel_id="channelId",
            odata_type="@odata.type",
        )
        """
        _response = self._raw_client.create_channel_all_member(
            team_id,
            channel_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_channel_all_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of membership records associated with the channel, including both direct and indirect members of shared channels.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_all_member(
            team_id="teamId",
            channel_id="channelId",
            conversation_member_id="conversationMemberId",
        )
        """
        _response = self._raw_client.get_channel_all_member(
            team_id, channel_id, conversation_member_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_channel_all_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_channel_all_member(
            team_id="teamId",
            channel_id="channelId",
            conversation_member_id="conversationMemberId",
        )
        """
        _response = self._raw_client.delete_channel_all_member(
            team_id, channel_id, conversation_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_channel_all_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_channel_all_member(
            team_id="teamId",
            channel_id="channelId",
            conversation_member_id="conversationMemberId",
            odata_type="@odata.type",
        )
        """
        _response = self._raw_client.update_channel_all_member(
            team_id,
            channel_id,
            conversation_member_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def count_channel_all_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_channel_all_members(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.count_channel_all_members(
            team_id, channel_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def add_channel_all_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.add_channel_all_members(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.add_channel_all_members(
            team_id, channel_id, values=values, request_options=request_options
        )
        return _response.data

    def remove_channel_all_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.remove_channel_all_members(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.remove_channel_all_members(
            team_id, channel_id, values=values, request_options=request_options
        )
        return _response.data

    def list_channel_enabled_apps(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a list of the enabled apps in the specified channel within a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_channel_enabled_apps(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.list_channel_enabled_apps(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def get_channel_enabled_app(
        self,
        team_id: str,
        channel_id: str,
        teams_app_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get an enabled app in the specified channel within a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        teams_app_id : str
            The unique identifier of teamsApp

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_enabled_app(
            team_id="teamId",
            channel_id="channelId",
            teams_app_id="teamsAppId",
        )
        """
        _response = self._raw_client.get_channel_enabled_app(
            team_id, channel_id, teams_app_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def count_channel_enabled_apps(
        self,
        team_id: str,
        channel_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_channel_enabled_apps(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.count_channel_enabled_apps(
            team_id, channel_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def get_channel_files_folder(
        self,
        team_id: str,
        channel_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the metadata for the location where the files of a channel are stored.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_files_folder(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.get_channel_files_folder(
            team_id, channel_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def get_channel_files_folder_content(
        self,
        team_id: str,
        channel_id: str,
        *,
        format: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        format : typing.Optional[str]
            Format of the content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_files_folder_content(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.get_channel_files_folder_content(
            team_id, channel_id, format=format, request_options=request_options
        )
        return _response.data

    def update_channel_files_folder_content(
        self,
        team_id: str,
        channel_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = self._raw_client.update_channel_files_folder_content(
            team_id, channel_id, request=request, request_options=request_options
        )
        return _response.data

    def delete_channel_files_folder_content(
        self,
        team_id: str,
        channel_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_channel_files_folder_content(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.delete_channel_files_folder_content(
            team_id, channel_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def list_channel_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a list of members in a channel, including direct members of standard, private, and shared channels. Use the List allMembers API to retrieve both direct and indirect members of a shared channel. This method supports federation. Only a user who is a member of the shared channel can retrieve the channel member list.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_channel_members(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.list_channel_members(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_channel_member(
        self,
        team_id: str,
        channel_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add a conversationMember to a channel. This operation is allowed only for channels with a membershipType value of private or shared.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_channel_member(
            team_id="teamId",
            channel_id="channelId",
            odata_type="@odata.type",
        )
        """
        _response = self._raw_client.create_channel_member(
            team_id,
            channel_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_channel_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a conversationMember from a channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_member(
            team_id="teamId",
            channel_id="channelId",
            conversation_member_id="conversationMemberId",
        )
        """
        _response = self._raw_client.get_channel_member(
            team_id, channel_id, conversation_member_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_channel_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a conversationMember from a channel. This operation is allowed only for channels with a membershipType value of private or shared.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_channel_member(
            team_id="teamId",
            channel_id="channelId",
            conversation_member_id="conversationMemberId",
        )
        """
        _response = self._raw_client.delete_channel_member(
            team_id, channel_id, conversation_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_channel_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the role of a conversationMember in a channel. This operation is allowed only for channels with a membershipType value of private or shared.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_channel_member(
            team_id="teamId",
            channel_id="channelId",
            conversation_member_id="conversationMemberId",
            odata_type="@odata.type",
        )
        """
        _response = self._raw_client.update_channel_member(
            team_id,
            channel_id,
            conversation_member_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def count_channel_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_channel_members(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.count_channel_members(
            team_id, channel_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def add_channel_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.add_channel_members(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.add_channel_members(
            team_id, channel_id, values=values, request_options=request_options
        )
        return _response.data

    def remove_channel_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.remove_channel_members(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.remove_channel_members(
            team_id, channel_id, values=values, request_options=request_options
        )
        return _response.data

    def list_channel_messages(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of messages (without the replies) in a channel of a team.  To get the replies for a message, call the list message replies or the get message reply API.  This method supports federation. To list channel messages in application context, the request must be made from the tenant that the channel owner belongs to (represented by the tenantId property on the channel).

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_channel_messages(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.list_channel_messages(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_channel_message(
        self,
        team_id: str,
        channel_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Send a new chatMessage in the specified channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_channel_message(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.create_channel_message(
            team_id,
            channel_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve a single message or a message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_message(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.get_channel_message(
            team_id, channel_id, chat_message_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_channel_message(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.delete_channel_message(
            team_id, channel_id, chat_message_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a chatMessage object.
        Except for the policyViolation property, all properties of a chatMessage can be updated in delegated permissions scenarios.
        Only the policyViolation property of a chatMessage can be updated in application permissions scenarios. The update only works for chats where members are Microsoft Teams users. If one of the participants is using Skype, the operation fails. This method doesn't support federation. Only the user in the tenant who sent the message can perform data loss prevention (DLP) updates on the specified chat message.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_channel_message(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.update_channel_message(
            team_id,
            channel_id,
            chat_message_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def list_channel_message_hosted_contents(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_channel_message_hosted_contents(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.list_channel_message_hosted_contents(
            team_id,
            channel_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_channel_message_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_channel_message_hosted_content(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.create_channel_message_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_channel_message_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_message_hosted_content(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.get_channel_message_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_hosted_content_id,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def delete_channel_message_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_channel_message_hosted_content(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.delete_channel_message_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    def update_channel_message_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_channel_message_hosted_content(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.update_channel_message_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_hosted_content_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_channel_message_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_message_hosted_content_value(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.get_channel_message_hosted_content_value(
            team_id, channel_id, chat_message_id, chat_message_hosted_content_id, request_options=request_options
        )
        return _response.data

    def update_channel_message_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = self._raw_client.update_channel_message_hosted_content_value(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_hosted_content_id,
            request=request,
            request_options=request_options,
        )
        return _response.data

    def delete_channel_message_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_channel_message_hosted_content_value(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.delete_channel_message_hosted_content_value(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    def count_channel_message_hosted_contents(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_channel_message_hosted_contents(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.count_channel_message_hosted_contents(
            team_id, channel_id, chat_message_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def set_reaction_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.set_reaction_channel_message(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.set_reaction_channel_message(
            team_id, channel_id, chat_message_id, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    def soft_delete_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.soft_delete_channel_message(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.soft_delete_channel_message(
            team_id, channel_id, chat_message_id, request_options=request_options
        )
        return _response.data

    def undo_soft_delete_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.undo_soft_delete_channel_message(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.undo_soft_delete_channel_message(
            team_id, channel_id, chat_message_id, request_options=request_options
        )
        return _response.data

    def unset_reaction_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.unset_reaction_channel_message(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.unset_reaction_channel_message(
            team_id, channel_id, chat_message_id, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    def list_channel_message_replies(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        List all the replies to a message in a channel of a team. This method lists only the replies of the specified message, if any. To get the message itself, call get channel message.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_channel_message_replies(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.list_channel_message_replies(
            team_id,
            channel_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new reply to a chatMessage in a specified channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_channel_message_reply(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.create_channel_message_reply(
            team_id,
            channel_id,
            chat_message_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve a single message or a message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_message_reply(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.get_channel_message_reply(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def delete_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_channel_message_reply(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.delete_channel_message_reply(
            team_id, channel_id, chat_message_id, chat_message_id1, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_channel_message_reply(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.update_channel_message_reply(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def list_channel_message_reply_hosted_contents(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_channel_message_reply_hosted_contents(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.list_channel_message_reply_hosted_contents(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_channel_message_reply_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_channel_message_reply_hosted_content(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.create_channel_message_reply_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_channel_message_reply_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_message_reply_hosted_content(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.get_channel_message_reply_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def delete_channel_message_reply_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_channel_message_reply_hosted_content(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.delete_channel_message_reply_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    def update_channel_message_reply_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_channel_message_reply_hosted_content(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.update_channel_message_reply_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_message_reply_hosted_content_value(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.get_channel_message_reply_hosted_content_value(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            request_options=request_options,
        )
        return _response.data

    def update_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = self._raw_client.update_channel_message_reply_hosted_content_value(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            request=request,
            request_options=request_options,
        )
        return _response.data

    def delete_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_channel_message_reply_hosted_content_value(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.delete_channel_message_reply_hosted_content_value(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    def count_channel_message_reply_hosted_contents(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_channel_message_reply_hosted_contents(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.count_channel_message_reply_hosted_contents(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            search=search,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    def set_reaction_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.set_reaction_channel_message_reply(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.set_reaction_channel_message_reply(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            reaction_type=reaction_type,
            request_options=request_options,
        )
        return _response.data

    def soft_delete_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.soft_delete_channel_message_reply(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.soft_delete_channel_message_reply(
            team_id, channel_id, chat_message_id, chat_message_id1, request_options=request_options
        )
        return _response.data

    def undo_soft_delete_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.undo_soft_delete_channel_message_reply(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.undo_soft_delete_channel_message_reply(
            team_id, channel_id, chat_message_id, chat_message_id1, request_options=request_options
        )
        return _response.data

    def unset_reaction_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.unset_reaction_channel_message_reply(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.unset_reaction_channel_message_reply(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            reaction_type=reaction_type,
            request_options=request_options,
        )
        return _response.data

    def count_channel_message_replies(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_channel_message_replies(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.count_channel_message_replies(
            team_id, channel_id, chat_message_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def get_channel_message_replies_delta(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_message_replies_delta(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.get_channel_message_replies_delta(
            team_id,
            channel_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def reply_with_quote_channel_message_replies(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        reply_message: typing.Optional[ReplyWithQuoteRequestReplyMessage] = OMIT,
        message_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Reply with quote to a single chat message or multiple chat messages in a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        reply_message : typing.Optional[ReplyWithQuoteRequestReplyMessage]

        message_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.reply_with_quote_channel_message_replies(
            team_id="teamId",
            channel_id="channelId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.reply_with_quote_channel_message_replies(
            team_id,
            channel_id,
            chat_message_id,
            reply_message=reply_message,
            message_ids=message_ids,
            request_options=request_options,
        )
        return _response.data

    def count_channel_messages(
        self,
        team_id: str,
        channel_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_channel_messages(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.count_channel_messages(
            team_id, channel_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def get_channel_messages_delta(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_messages_delta(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.get_channel_messages_delta(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def reply_with_quote_channel_messages(
        self,
        team_id: str,
        channel_id: str,
        *,
        reply_message: typing.Optional[ReplyWithQuoteRequestReplyMessage] = OMIT,
        message_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Reply with quote to a single chat message or multiple chat messages in a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        reply_message : typing.Optional[ReplyWithQuoteRequestReplyMessage]

        message_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.reply_with_quote_channel_messages(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.reply_with_quote_channel_messages(
            team_id, channel_id, reply_message=reply_message, message_ids=message_ids, request_options=request_options
        )
        return _response.data

    def list_channel_tabs(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of tabs in the specified channel within a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_channel_tabs(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.list_channel_tabs(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_channel_tab(
        self,
        team_id: str,
        channel_id: str,
        *,
        configuration: typing.Optional[TeamsTabConfiguration] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add (pin) a tab to the specified channel within a team. The app must be preinstalled in the team and have the configurableTabs property defined in the app manifest.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        configuration : typing.Optional[TeamsTabConfiguration]
            Container for custom settings applied to a tab. The tab is considered configured only once this property is set

        display_name : typing.Optional[str]
            Name of the tab

        web_url : typing.Optional[str]
            Deep link URL of the tab instance. Read-only

        odata_type : typing.Optional[str]

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_channel_tab(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.create_channel_tab(
            team_id,
            channel_id,
            configuration=configuration,
            display_name=display_name,
            web_url=web_url,
            odata_type=odata_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_channel_tab(
        self,
        team_id: str,
        channel_id: str,
        teams_tab_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the properties and relationships of the specified tab in a channel within a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        teams_tab_id : str
            The unique identifier of teamsTab

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_tab(
            team_id="teamId",
            channel_id="channelId",
            teams_tab_id="teamsTabId",
        )
        """
        _response = self._raw_client.get_channel_tab(
            team_id, channel_id, teams_tab_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_channel_tab(
        self,
        team_id: str,
        channel_id: str,
        teams_tab_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Removes (unpins) a tab from the specified channel within a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        teams_tab_id : str
            The unique identifier of teamsTab

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_channel_tab(
            team_id="teamId",
            channel_id="channelId",
            teams_tab_id="teamsTabId",
        )
        """
        _response = self._raw_client.delete_channel_tab(
            team_id, channel_id, teams_tab_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_channel_tab(
        self,
        team_id: str,
        channel_id: str,
        teams_tab_id: str,
        *,
        configuration: typing.Optional[TeamsTabConfiguration] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the properties of the specified tab.
        This API can be used to configure the content of the tab.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        teams_tab_id : str
            The unique identifier of teamsTab

        configuration : typing.Optional[TeamsTabConfiguration]
            Container for custom settings applied to a tab. The tab is considered configured only once this property is set

        display_name : typing.Optional[str]
            Name of the tab

        web_url : typing.Optional[str]
            Deep link URL of the tab instance. Read-only

        odata_type : typing.Optional[str]

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_channel_tab(
            team_id="teamId",
            channel_id="channelId",
            teams_tab_id="teamsTabId",
        )
        """
        _response = self._raw_client.update_channel_tab(
            team_id,
            channel_id,
            teams_tab_id,
            configuration=configuration,
            display_name=display_name,
            web_url=web_url,
            odata_type=odata_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_channel_tab_teams_app(
        self,
        team_id: str,
        channel_id: str,
        teams_tab_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The application that is linked to the tab. This can't be changed after tab creation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        teams_tab_id : str
            The unique identifier of teamsTab

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_channel_tab_teams_app(
            team_id="teamId",
            channel_id="channelId",
            teams_tab_id="teamsTabId",
        )
        """
        _response = self._raw_client.get_channel_tab_teams_app(
            team_id, channel_id, teams_tab_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def count_channel_tabs(
        self,
        team_id: str,
        channel_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_channel_tabs(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.count_channel_tabs(
            team_id, channel_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def count_channels(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_channels(
            team_id="teamId",
        )
        """
        _response = self._raw_client.count_channels(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def get_all_channel_messages(
        self,
        team_id: str,
        *,
        model: typing.Optional[str] = None,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve messages across all channels in a team, including text, audio, and video conversations. To learn more about how to use the Microsoft Teams export APIs to export content, see Export content with the Microsoft Teams export APIs.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        model : typing.Optional[str]
            The payment model for the API

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_all_channel_messages(
            team_id="teamId",
        )
        """
        _response = self._raw_client.get_all_channel_messages(
            team_id,
            model=model,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def get_all_retained_channel_messages(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get all retained messages across all channels in a team. To learn more about how to use the Microsoft Teams export APIs to export content, see Export content with the Microsoft Teams export APIs.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_all_retained_channel_messages(
            team_id="teamId",
        )
        """
        _response = self._raw_client.get_all_retained_channel_messages(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def list_incoming_channels(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of incoming channels (channels shared with a team).

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_incoming_channels(
            team_id="teamId",
        )
        """
        _response = self._raw_client.list_incoming_channels(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def get_incoming_channel(
        self,
        team_id: str,
        channel_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        List of channels shared with the team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_incoming_channel(
            team_id="teamId",
            channel_id="channelId",
        )
        """
        _response = self._raw_client.get_incoming_channel(
            team_id, channel_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def count_incoming_channels(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_incoming_channels(
            team_id="teamId",
        )
        """
        _response = self._raw_client.count_incoming_channels(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def get_primary_channel(
        self,
        team_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the default channel, General, of a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel(
            team_id="teamId",
        )
        """
        _response = self._raw_client.get_primary_channel(
            team_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_primary_channel(
        self,
        team_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_primary_channel(
            team_id="teamId",
        )
        """
        _response = self._raw_client.delete_primary_channel(team_id, if_match=if_match, request_options=request_options)
        return _response.data

    def update_primary_channel(
        self,
        team_id: str,
        *,
        summary: typing.Optional[ChannelSummary] = OMIT,
        membership_type: typing.Optional[ChannelMembershipType] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        original_created_date_time: typing.Optional[dt.datetime] = OMIT,
        migration_mode: typing.Optional[ChannelMigrationMode] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        layout_type: typing.Optional[ChannelLayoutType] = OMIT,
        is_favorite_by_default: typing.Optional[bool] = OMIT,
        email: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        summary : typing.Optional[ChannelSummary]
            Contains summary information about the channel, including number of owners, members, guests, and an indicator for members from other tenants. The summary property will only be returned if it is specified in the $select clause of the Get channel method

        membership_type : typing.Optional[ChannelMembershipType]
            The type of the channel. Can be set during creation and can't be changed. The possible values are: standard, private, unknownFutureValue, shared. The default value is standard. Use the Prefer: include-unknown-enum-members request header to get the following members in this evolvable enum: shared

        display_name : typing.Optional[str]
            Channel name as it will appear to the user in Microsoft Teams. The maximum length is 50 characters

        is_archived : typing.Optional[bool]
            Indicates whether the channel is archived. Read-only

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the channel was created

        description : typing.Optional[str]
            Optional textual description for the channel

        original_created_date_time : typing.Optional[dt.datetime]
            Timestamp of the original creation time for the channel. The value is null if the channel never entered migration mode

        migration_mode : typing.Optional[ChannelMigrationMode]
            Indicates whether a channel is in migration mode. This value is null for channels that never entered migration mode. The possible values are: inProgress, completed, unknownFutureValue

        web_url : typing.Optional[str]
            A hyperlink that will go to the channel in Microsoft Teams. This is the URL that you get when you right-click a channel in Microsoft Teams and select Get link to channel. This URL should be treated as an opaque blob, and not parsed. Read-only

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        layout_type : typing.Optional[ChannelLayoutType]
            The layout type of the channel. It can be set during creation and updated later. The possible values are: post, chat, unknownFutureValue. The default value is post. Channels with the post layout use a traditional post‑reply conversation format, and channels with the chat layout provide a chat‑like threading experience similar to group chats

        is_favorite_by_default : typing.Optional[bool]
            Indicates whether the channel should be marked as recommended for all members of the team to show in their channel list. Note: All recommended channels automatically show in the channels list for education and frontline worker users. The property can only be set programmatically via the Create team method. The default value is false

        email : typing.Optional[str]
            The email address for sending messages to the channel. Read-only

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_primary_channel(
            team_id="teamId",
        )
        """
        _response = self._raw_client.update_primary_channel(
            team_id,
            summary=summary,
            membership_type=membership_type,
            display_name=display_name,
            is_archived=is_archived,
            odata_type=odata_type,
            created_date_time=created_date_time,
            description=description,
            original_created_date_time=original_created_date_time,
            migration_mode=migration_mode,
            web_url=web_url,
            tenant_id=tenant_id,
            layout_type=layout_type,
            is_favorite_by_default=is_favorite_by_default,
            email=email,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def list_primary_channel_all_members(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of membership records associated with the channel, including both direct and indirect members of shared channels.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_primary_channel_all_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.list_primary_channel_all_members(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_primary_channel_all_member(
        self,
        team_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_primary_channel_all_member(
            team_id="teamId",
            odata_type="@odata.type",
        )
        """
        _response = self._raw_client.create_primary_channel_all_member(
            team_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_primary_channel_all_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of membership records associated with the channel, including both direct and indirect members of shared channels.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_all_member(
            team_id="teamId",
            conversation_member_id="conversationMemberId",
        )
        """
        _response = self._raw_client.get_primary_channel_all_member(
            team_id, conversation_member_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_primary_channel_all_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_primary_channel_all_member(
            team_id="teamId",
            conversation_member_id="conversationMemberId",
        )
        """
        _response = self._raw_client.delete_primary_channel_all_member(
            team_id, conversation_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_primary_channel_all_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_primary_channel_all_member(
            team_id="teamId",
            conversation_member_id="conversationMemberId",
            odata_type="@odata.type",
        )
        """
        _response = self._raw_client.update_primary_channel_all_member(
            team_id,
            conversation_member_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def count_primary_channel_all_members(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_primary_channel_all_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.count_primary_channel_all_members(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def add_primary_channel_all_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.add_primary_channel_all_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.add_primary_channel_all_members(
            team_id, values=values, request_options=request_options
        )
        return _response.data

    def remove_primary_channel_all_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.remove_primary_channel_all_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.remove_primary_channel_all_members(
            team_id, values=values, request_options=request_options
        )
        return _response.data

    def list_primary_channel_enabled_apps(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of enabled apps in the channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_primary_channel_enabled_apps(
            team_id="teamId",
        )
        """
        _response = self._raw_client.list_primary_channel_enabled_apps(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def get_primary_channel_enabled_app(
        self,
        team_id: str,
        teams_app_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of enabled apps in the channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_app_id : str
            The unique identifier of teamsApp

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_enabled_app(
            team_id="teamId",
            teams_app_id="teamsAppId",
        )
        """
        _response = self._raw_client.get_primary_channel_enabled_app(
            team_id, teams_app_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def count_primary_channel_enabled_apps(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_primary_channel_enabled_apps(
            team_id="teamId",
        )
        """
        _response = self._raw_client.count_primary_channel_enabled_apps(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def get_primary_channel_files_folder(
        self,
        team_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Metadata for the location where the channel's files are stored.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_files_folder(
            team_id="teamId",
        )
        """
        _response = self._raw_client.get_primary_channel_files_folder(
            team_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def get_primary_channel_files_folder_content(
        self,
        team_id: str,
        *,
        format: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        format : typing.Optional[str]
            Format of the content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_files_folder_content(
            team_id="teamId",
        )
        """
        _response = self._raw_client.get_primary_channel_files_folder_content(
            team_id, format=format, request_options=request_options
        )
        return _response.data

    def update_primary_channel_files_folder_content(
        self,
        team_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = self._raw_client.update_primary_channel_files_folder_content(
            team_id, request=request, request_options=request_options
        )
        return _response.data

    def delete_primary_channel_files_folder_content(
        self,
        team_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_primary_channel_files_folder_content(
            team_id="teamId",
        )
        """
        _response = self._raw_client.delete_primary_channel_files_folder_content(
            team_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def list_primary_channel_members(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of membership records associated with the channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_primary_channel_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.list_primary_channel_members(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_primary_channel_member(
        self,
        team_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_primary_channel_member(
            team_id="teamId",
            odata_type="@odata.type",
        )
        """
        _response = self._raw_client.create_primary_channel_member(
            team_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_primary_channel_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of membership records associated with the channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_member(
            team_id="teamId",
            conversation_member_id="conversationMemberId",
        )
        """
        _response = self._raw_client.get_primary_channel_member(
            team_id, conversation_member_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_primary_channel_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_primary_channel_member(
            team_id="teamId",
            conversation_member_id="conversationMemberId",
        )
        """
        _response = self._raw_client.delete_primary_channel_member(
            team_id, conversation_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_primary_channel_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_primary_channel_member(
            team_id="teamId",
            conversation_member_id="conversationMemberId",
            odata_type="@odata.type",
        )
        """
        _response = self._raw_client.update_primary_channel_member(
            team_id,
            conversation_member_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def count_primary_channel_members(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_primary_channel_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.count_primary_channel_members(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def add_primary_channel_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.add_primary_channel_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.add_primary_channel_members(
            team_id, values=values, request_options=request_options
        )
        return _response.data

    def remove_primary_channel_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.remove_primary_channel_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.remove_primary_channel_members(
            team_id, values=values, request_options=request_options
        )
        return _response.data

    def list_primary_channel_messages(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of all the messages in the channel. A navigation property. Nullable.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_primary_channel_messages(
            team_id="teamId",
        )
        """
        _response = self._raw_client.list_primary_channel_messages(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_primary_channel_message(
        self,
        team_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_primary_channel_message(
            team_id="teamId",
        )
        """
        _response = self._raw_client.create_primary_channel_message(
            team_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_primary_channel_message(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of all the messages in the channel. A navigation property. Nullable.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_message(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.get_primary_channel_message(
            team_id, chat_message_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_primary_channel_message(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_primary_channel_message(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.delete_primary_channel_message(
            team_id, chat_message_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_primary_channel_message(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_primary_channel_message(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.update_primary_channel_message(
            team_id,
            chat_message_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def list_primary_channel_message_hosted_contents(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_primary_channel_message_hosted_contents(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.list_primary_channel_message_hosted_contents(
            team_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_primary_channel_message_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_primary_channel_message_hosted_content(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.create_primary_channel_message_hosted_content(
            team_id,
            chat_message_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_primary_channel_message_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_message_hosted_content(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.get_primary_channel_message_hosted_content(
            team_id,
            chat_message_id,
            chat_message_hosted_content_id,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def delete_primary_channel_message_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_primary_channel_message_hosted_content(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.delete_primary_channel_message_hosted_content(
            team_id, chat_message_id, chat_message_hosted_content_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_primary_channel_message_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_primary_channel_message_hosted_content(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.update_primary_channel_message_hosted_content(
            team_id,
            chat_message_id,
            chat_message_hosted_content_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_primary_channel_message_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_message_hosted_content_value(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.get_primary_channel_message_hosted_content_value(
            team_id, chat_message_id, chat_message_hosted_content_id, request_options=request_options
        )
        return _response.data

    def update_primary_channel_message_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = self._raw_client.update_primary_channel_message_hosted_content_value(
            team_id, chat_message_id, chat_message_hosted_content_id, request=request, request_options=request_options
        )
        return _response.data

    def delete_primary_channel_message_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_primary_channel_message_hosted_content_value(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.delete_primary_channel_message_hosted_content_value(
            team_id, chat_message_id, chat_message_hosted_content_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def count_primary_channel_message_hosted_contents(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_primary_channel_message_hosted_contents(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.count_primary_channel_message_hosted_contents(
            team_id, chat_message_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def set_reaction_primary_channel_message(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.set_reaction_primary_channel_message(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.set_reaction_primary_channel_message(
            team_id, chat_message_id, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    def soft_delete_primary_channel_message(
        self, team_id: str, chat_message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.soft_delete_primary_channel_message(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.soft_delete_primary_channel_message(
            team_id, chat_message_id, request_options=request_options
        )
        return _response.data

    def undo_soft_delete_primary_channel_message(
        self, team_id: str, chat_message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.undo_soft_delete_primary_channel_message(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.undo_soft_delete_primary_channel_message(
            team_id, chat_message_id, request_options=request_options
        )
        return _response.data

    def unset_reaction_primary_channel_message(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.unset_reaction_primary_channel_message(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.unset_reaction_primary_channel_message(
            team_id, chat_message_id, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    def list_primary_channel_message_replies(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Replies for a specified message. Supports $expand for channel messages.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_primary_channel_message_replies(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.list_primary_channel_message_replies(
            team_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_primary_channel_message_reply(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.create_primary_channel_message_reply(
            team_id,
            chat_message_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Replies for a specified message. Supports $expand for channel messages.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_message_reply(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.get_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_primary_channel_message_reply(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.delete_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_primary_channel_message_reply(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.update_primary_channel_message_reply(
            team_id,
            chat_message_id,
            chat_message_id1,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def list_primary_channel_message_reply_hosted_contents(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_primary_channel_message_reply_hosted_contents(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.list_primary_channel_message_reply_hosted_contents(
            team_id,
            chat_message_id,
            chat_message_id1,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_primary_channel_message_reply_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_primary_channel_message_reply_hosted_content(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.create_primary_channel_message_reply_hosted_content(
            team_id,
            chat_message_id,
            chat_message_id1,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_primary_channel_message_reply_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_message_reply_hosted_content(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.get_primary_channel_message_reply_hosted_content(
            team_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def delete_primary_channel_message_reply_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_primary_channel_message_reply_hosted_content(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.delete_primary_channel_message_reply_hosted_content(
            team_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    def update_primary_channel_message_reply_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_primary_channel_message_reply_hosted_content(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.update_primary_channel_message_reply_hosted_content(
            team_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_primary_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_message_reply_hosted_content_value(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.get_primary_channel_message_reply_hosted_content_value(
            team_id, chat_message_id, chat_message_id1, chat_message_hosted_content_id, request_options=request_options
        )
        return _response.data

    def update_primary_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = self._raw_client.update_primary_channel_message_reply_hosted_content_value(
            team_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            request=request,
            request_options=request_options,
        )
        return _response.data

    def delete_primary_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_primary_channel_message_reply_hosted_content_value(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
            chat_message_hosted_content_id="chatMessageHostedContentId",
        )
        """
        _response = self._raw_client.delete_primary_channel_message_reply_hosted_content_value(
            team_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    def count_primary_channel_message_reply_hosted_contents(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_primary_channel_message_reply_hosted_contents(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.count_primary_channel_message_reply_hosted_contents(
            team_id, chat_message_id, chat_message_id1, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def set_reaction_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.set_reaction_primary_channel_message_reply(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.set_reaction_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    def soft_delete_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.soft_delete_primary_channel_message_reply(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.soft_delete_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, request_options=request_options
        )
        return _response.data

    def undo_soft_delete_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.undo_soft_delete_primary_channel_message_reply(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.undo_soft_delete_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, request_options=request_options
        )
        return _response.data

    def unset_reaction_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.unset_reaction_primary_channel_message_reply(
            team_id="teamId",
            chat_message_id="chatMessageId",
            chat_message_id1="chatMessageId1",
        )
        """
        _response = self._raw_client.unset_reaction_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    def count_primary_channel_message_replies(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_primary_channel_message_replies(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.count_primary_channel_message_replies(
            team_id, chat_message_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def get_primary_channel_message_replies_delta(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_message_replies_delta(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.get_primary_channel_message_replies_delta(
            team_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def reply_with_quote_primary_channel_message_replies(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        reply_message: typing.Optional[ReplyWithQuoteRequestReplyMessage] = OMIT,
        message_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Reply with quote to a single chat message or multiple chat messages in a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        reply_message : typing.Optional[ReplyWithQuoteRequestReplyMessage]

        message_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.reply_with_quote_primary_channel_message_replies(
            team_id="teamId",
            chat_message_id="chatMessageId",
        )
        """
        _response = self._raw_client.reply_with_quote_primary_channel_message_replies(
            team_id,
            chat_message_id,
            reply_message=reply_message,
            message_ids=message_ids,
            request_options=request_options,
        )
        return _response.data

    def count_primary_channel_messages(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_primary_channel_messages(
            team_id="teamId",
        )
        """
        _response = self._raw_client.count_primary_channel_messages(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def get_primary_channel_messages_delta(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_messages_delta(
            team_id="teamId",
        )
        """
        _response = self._raw_client.get_primary_channel_messages_delta(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def reply_with_quote_primary_channel_messages(
        self,
        team_id: str,
        *,
        reply_message: typing.Optional[ReplyWithQuoteRequestReplyMessage] = OMIT,
        message_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Reply with quote to a single chat message or multiple chat messages in a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        reply_message : typing.Optional[ReplyWithQuoteRequestReplyMessage]

        message_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.reply_with_quote_primary_channel_messages(
            team_id="teamId",
        )
        """
        _response = self._raw_client.reply_with_quote_primary_channel_messages(
            team_id, reply_message=reply_message, message_ids=message_ids, request_options=request_options
        )
        return _response.data

    def list_primary_channel_tabs(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of all the tabs in the channel. A navigation property.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.list_primary_channel_tabs(
            team_id="teamId",
        )
        """
        _response = self._raw_client.list_primary_channel_tabs(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_primary_channel_tab(
        self,
        team_id: str,
        *,
        configuration: typing.Optional[TeamsTabConfiguration] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        configuration : typing.Optional[TeamsTabConfiguration]
            Container for custom settings applied to a tab. The tab is considered configured only once this property is set

        display_name : typing.Optional[str]
            Name of the tab

        web_url : typing.Optional[str]
            Deep link URL of the tab instance. Read-only

        odata_type : typing.Optional[str]

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.create_primary_channel_tab(
            team_id="teamId",
        )
        """
        _response = self._raw_client.create_primary_channel_tab(
            team_id,
            configuration=configuration,
            display_name=display_name,
            web_url=web_url,
            odata_type=odata_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_primary_channel_tab(
        self,
        team_id: str,
        teams_tab_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of all the tabs in the channel. A navigation property.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_tab_id : str
            The unique identifier of teamsTab

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_tab(
            team_id="teamId",
            teams_tab_id="teamsTabId",
        )
        """
        _response = self._raw_client.get_primary_channel_tab(
            team_id, teams_tab_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_primary_channel_tab(
        self,
        team_id: str,
        teams_tab_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_tab_id : str
            The unique identifier of teamsTab

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.delete_primary_channel_tab(
            team_id="teamId",
            teams_tab_id="teamsTabId",
        )
        """
        _response = self._raw_client.delete_primary_channel_tab(
            team_id, teams_tab_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_primary_channel_tab(
        self,
        team_id: str,
        teams_tab_id: str,
        *,
        configuration: typing.Optional[TeamsTabConfiguration] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_tab_id : str
            The unique identifier of teamsTab

        configuration : typing.Optional[TeamsTabConfiguration]
            Container for custom settings applied to a tab. The tab is considered configured only once this property is set

        display_name : typing.Optional[str]
            Name of the tab

        web_url : typing.Optional[str]
            Deep link URL of the tab instance. Read-only

        odata_type : typing.Optional[str]

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.update_primary_channel_tab(
            team_id="teamId",
            teams_tab_id="teamsTabId",
        )
        """
        _response = self._raw_client.update_primary_channel_tab(
            team_id,
            teams_tab_id,
            configuration=configuration,
            display_name=display_name,
            web_url=web_url,
            odata_type=odata_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_primary_channel_tab_teams_app(
        self,
        team_id: str,
        teams_tab_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The application that is linked to the tab. This can't be changed after tab creation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_tab_id : str
            The unique identifier of teamsTab

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.get_primary_channel_tab_teams_app(
            team_id="teamId",
            teams_tab_id="teamsTabId",
        )
        """
        _response = self._raw_client.get_primary_channel_tab_teams_app(
            team_id, teams_tab_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def count_primary_channel_tabs(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.teams_channel.count_primary_channel_tabs(
            team_id="teamId",
        )
        """
        _response = self._raw_client.count_primary_channel_tabs(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data


class AsyncTeamsChannelClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTeamsChannelClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTeamsChannelClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTeamsChannelClient
        """
        return self._raw_client

    async def list_all_channels(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of channels either in this team or shared with this team (incoming channels).

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_all_channels(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_channels(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def get_all_channel(
        self,
        team_id: str,
        channel_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        List of channels either hosted in or shared with the team (incoming channels).

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_all_channel(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_channel(
            team_id, channel_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def count_all_channels(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_all_channels(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_all_channels(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def list_channels(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of channels in this team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_channels(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_channels(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_channel(
        self,
        team_id: str,
        *,
        summary: typing.Optional[ChannelSummary] = OMIT,
        membership_type: typing.Optional[ChannelMembershipType] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        original_created_date_time: typing.Optional[dt.datetime] = OMIT,
        migration_mode: typing.Optional[ChannelMigrationMode] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        layout_type: typing.Optional[ChannelLayoutType] = OMIT,
        is_favorite_by_default: typing.Optional[bool] = OMIT,
        email: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new channel in a team, as specified in the request body. When you create a channel, the maximum length of the channel's displayName is 50 characters. This is the name that appears to the user in Microsoft Teams. If you're creating a private channel, you can add a maximum of 200 members.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        summary : typing.Optional[ChannelSummary]
            Contains summary information about the channel, including number of owners, members, guests, and an indicator for members from other tenants. The summary property will only be returned if it is specified in the $select clause of the Get channel method

        membership_type : typing.Optional[ChannelMembershipType]
            The type of the channel. Can be set during creation and can't be changed. The possible values are: standard, private, unknownFutureValue, shared. The default value is standard. Use the Prefer: include-unknown-enum-members request header to get the following members in this evolvable enum: shared

        display_name : typing.Optional[str]
            Channel name as it will appear to the user in Microsoft Teams. The maximum length is 50 characters

        is_archived : typing.Optional[bool]
            Indicates whether the channel is archived. Read-only

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the channel was created

        description : typing.Optional[str]
            Optional textual description for the channel

        original_created_date_time : typing.Optional[dt.datetime]
            Timestamp of the original creation time for the channel. The value is null if the channel never entered migration mode

        migration_mode : typing.Optional[ChannelMigrationMode]
            Indicates whether a channel is in migration mode. This value is null for channels that never entered migration mode. The possible values are: inProgress, completed, unknownFutureValue

        web_url : typing.Optional[str]
            A hyperlink that will go to the channel in Microsoft Teams. This is the URL that you get when you right-click a channel in Microsoft Teams and select Get link to channel. This URL should be treated as an opaque blob, and not parsed. Read-only

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        layout_type : typing.Optional[ChannelLayoutType]
            The layout type of the channel. It can be set during creation and updated later. The possible values are: post, chat, unknownFutureValue. The default value is post. Channels with the post layout use a traditional post‑reply conversation format, and channels with the chat layout provide a chat‑like threading experience similar to group chats

        is_favorite_by_default : typing.Optional[bool]
            Indicates whether the channel should be marked as recommended for all members of the team to show in their channel list. Note: All recommended channels automatically show in the channels list for education and frontline worker users. The property can only be set programmatically via the Create team method. The default value is false

        email : typing.Optional[str]
            The email address for sending messages to the channel. Read-only

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_channel(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_channel(
            team_id,
            summary=summary,
            membership_type=membership_type,
            display_name=display_name,
            is_archived=is_archived,
            odata_type=odata_type,
            created_date_time=created_date_time,
            description=description,
            original_created_date_time=original_created_date_time,
            migration_mode=migration_mode,
            web_url=web_url,
            tenant_id=tenant_id,
            layout_type=layout_type,
            is_favorite_by_default=is_favorite_by_default,
            email=email,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_channel(
        self,
        team_id: str,
        channel_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the properties and relationships of a channel. This method supports federation. Only a user who is a member of the shared channel can retrieve channel information.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel(
            team_id, channel_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_channel(
        self,
        team_id: str,
        channel_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete the channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_channel(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_channel(
            team_id, channel_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_channel(
        self,
        team_id: str,
        channel_id: str,
        *,
        summary: typing.Optional[ChannelSummary] = OMIT,
        membership_type: typing.Optional[ChannelMembershipType] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        original_created_date_time: typing.Optional[dt.datetime] = OMIT,
        migration_mode: typing.Optional[ChannelMigrationMode] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        layout_type: typing.Optional[ChannelLayoutType] = OMIT,
        is_favorite_by_default: typing.Optional[bool] = OMIT,
        email: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the properties of the specified channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        summary : typing.Optional[ChannelSummary]
            Contains summary information about the channel, including number of owners, members, guests, and an indicator for members from other tenants. The summary property will only be returned if it is specified in the $select clause of the Get channel method

        membership_type : typing.Optional[ChannelMembershipType]
            The type of the channel. Can be set during creation and can't be changed. The possible values are: standard, private, unknownFutureValue, shared. The default value is standard. Use the Prefer: include-unknown-enum-members request header to get the following members in this evolvable enum: shared

        display_name : typing.Optional[str]
            Channel name as it will appear to the user in Microsoft Teams. The maximum length is 50 characters

        is_archived : typing.Optional[bool]
            Indicates whether the channel is archived. Read-only

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the channel was created

        description : typing.Optional[str]
            Optional textual description for the channel

        original_created_date_time : typing.Optional[dt.datetime]
            Timestamp of the original creation time for the channel. The value is null if the channel never entered migration mode

        migration_mode : typing.Optional[ChannelMigrationMode]
            Indicates whether a channel is in migration mode. This value is null for channels that never entered migration mode. The possible values are: inProgress, completed, unknownFutureValue

        web_url : typing.Optional[str]
            A hyperlink that will go to the channel in Microsoft Teams. This is the URL that you get when you right-click a channel in Microsoft Teams and select Get link to channel. This URL should be treated as an opaque blob, and not parsed. Read-only

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        layout_type : typing.Optional[ChannelLayoutType]
            The layout type of the channel. It can be set during creation and updated later. The possible values are: post, chat, unknownFutureValue. The default value is post. Channels with the post layout use a traditional post‑reply conversation format, and channels with the chat layout provide a chat‑like threading experience similar to group chats

        is_favorite_by_default : typing.Optional[bool]
            Indicates whether the channel should be marked as recommended for all members of the team to show in their channel list. Note: All recommended channels automatically show in the channels list for education and frontline worker users. The property can only be set programmatically via the Create team method. The default value is false

        email : typing.Optional[str]
            The email address for sending messages to the channel. Read-only

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_channel(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_channel(
            team_id,
            channel_id,
            summary=summary,
            membership_type=membership_type,
            display_name=display_name,
            is_archived=is_archived,
            odata_type=odata_type,
            created_date_time=created_date_time,
            description=description,
            original_created_date_time=original_created_date_time,
            migration_mode=migration_mode,
            web_url=web_url,
            tenant_id=tenant_id,
            layout_type=layout_type,
            is_favorite_by_default=is_favorite_by_default,
            email=email,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def list_channel_all_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a list of all members in a channel. This API supports all channel types, including shared channels. For shared channels, the response includes:

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_channel_all_members(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_channel_all_members(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_channel_all_member(
        self,
        team_id: str,
        channel_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_channel_all_member(
                team_id="teamId",
                channel_id="channelId",
                odata_type="@odata.type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_channel_all_member(
            team_id,
            channel_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_channel_all_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of membership records associated with the channel, including both direct and indirect members of shared channels.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_all_member(
                team_id="teamId",
                channel_id="channelId",
                conversation_member_id="conversationMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_all_member(
            team_id, channel_id, conversation_member_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_channel_all_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_channel_all_member(
                team_id="teamId",
                channel_id="channelId",
                conversation_member_id="conversationMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_channel_all_member(
            team_id, channel_id, conversation_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_channel_all_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_channel_all_member(
                team_id="teamId",
                channel_id="channelId",
                conversation_member_id="conversationMemberId",
                odata_type="@odata.type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_channel_all_member(
            team_id,
            channel_id,
            conversation_member_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def count_channel_all_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_channel_all_members(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_channel_all_members(
            team_id, channel_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def add_channel_all_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.add_channel_all_members(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_channel_all_members(
            team_id, channel_id, values=values, request_options=request_options
        )
        return _response.data

    async def remove_channel_all_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.remove_channel_all_members(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_channel_all_members(
            team_id, channel_id, values=values, request_options=request_options
        )
        return _response.data

    async def list_channel_enabled_apps(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a list of the enabled apps in the specified channel within a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_channel_enabled_apps(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_channel_enabled_apps(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def get_channel_enabled_app(
        self,
        team_id: str,
        channel_id: str,
        teams_app_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get an enabled app in the specified channel within a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        teams_app_id : str
            The unique identifier of teamsApp

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_enabled_app(
                team_id="teamId",
                channel_id="channelId",
                teams_app_id="teamsAppId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_enabled_app(
            team_id, channel_id, teams_app_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def count_channel_enabled_apps(
        self,
        team_id: str,
        channel_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_channel_enabled_apps(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_channel_enabled_apps(
            team_id, channel_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def get_channel_files_folder(
        self,
        team_id: str,
        channel_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the metadata for the location where the files of a channel are stored.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_files_folder(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_files_folder(
            team_id, channel_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def get_channel_files_folder_content(
        self,
        team_id: str,
        channel_id: str,
        *,
        format: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        format : typing.Optional[str]
            Format of the content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_files_folder_content(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_files_folder_content(
            team_id, channel_id, format=format, request_options=request_options
        )
        return _response.data

    async def update_channel_files_folder_content(
        self,
        team_id: str,
        channel_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = await self._raw_client.update_channel_files_folder_content(
            team_id, channel_id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_channel_files_folder_content(
        self,
        team_id: str,
        channel_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_channel_files_folder_content(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_channel_files_folder_content(
            team_id, channel_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def list_channel_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a list of members in a channel, including direct members of standard, private, and shared channels. Use the List allMembers API to retrieve both direct and indirect members of a shared channel. This method supports federation. Only a user who is a member of the shared channel can retrieve the channel member list.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_channel_members(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_channel_members(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_channel_member(
        self,
        team_id: str,
        channel_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add a conversationMember to a channel. This operation is allowed only for channels with a membershipType value of private or shared.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_channel_member(
                team_id="teamId",
                channel_id="channelId",
                odata_type="@odata.type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_channel_member(
            team_id,
            channel_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_channel_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a conversationMember from a channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_member(
                team_id="teamId",
                channel_id="channelId",
                conversation_member_id="conversationMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_member(
            team_id, channel_id, conversation_member_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_channel_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a conversationMember from a channel. This operation is allowed only for channels with a membershipType value of private or shared.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_channel_member(
                team_id="teamId",
                channel_id="channelId",
                conversation_member_id="conversationMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_channel_member(
            team_id, channel_id, conversation_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_channel_member(
        self,
        team_id: str,
        channel_id: str,
        conversation_member_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the role of a conversationMember in a channel. This operation is allowed only for channels with a membershipType value of private or shared.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        conversation_member_id : str
            The unique identifier of conversationMember

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_channel_member(
                team_id="teamId",
                channel_id="channelId",
                conversation_member_id="conversationMemberId",
                odata_type="@odata.type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_channel_member(
            team_id,
            channel_id,
            conversation_member_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def count_channel_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_channel_members(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_channel_members(
            team_id, channel_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def add_channel_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.add_channel_members(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_channel_members(
            team_id, channel_id, values=values, request_options=request_options
        )
        return _response.data

    async def remove_channel_members(
        self,
        team_id: str,
        channel_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.remove_channel_members(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_channel_members(
            team_id, channel_id, values=values, request_options=request_options
        )
        return _response.data

    async def list_channel_messages(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of messages (without the replies) in a channel of a team.  To get the replies for a message, call the list message replies or the get message reply API.  This method supports federation. To list channel messages in application context, the request must be made from the tenant that the channel owner belongs to (represented by the tenantId property on the channel).

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_channel_messages(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_channel_messages(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_channel_message(
        self,
        team_id: str,
        channel_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Send a new chatMessage in the specified channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_channel_message(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_channel_message(
            team_id,
            channel_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve a single message or a message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_message(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_message(
            team_id, channel_id, chat_message_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_channel_message(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_channel_message(
            team_id, channel_id, chat_message_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a chatMessage object.
        Except for the policyViolation property, all properties of a chatMessage can be updated in delegated permissions scenarios.
        Only the policyViolation property of a chatMessage can be updated in application permissions scenarios. The update only works for chats where members are Microsoft Teams users. If one of the participants is using Skype, the operation fails. This method doesn't support federation. Only the user in the tenant who sent the message can perform data loss prevention (DLP) updates on the specified chat message.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_channel_message(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_channel_message(
            team_id,
            channel_id,
            chat_message_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def list_channel_message_hosted_contents(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_channel_message_hosted_contents(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_channel_message_hosted_contents(
            team_id,
            channel_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_channel_message_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_channel_message_hosted_content(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_channel_message_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_channel_message_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_message_hosted_content(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_message_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_hosted_content_id,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def delete_channel_message_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_channel_message_hosted_content(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_channel_message_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    async def update_channel_message_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_channel_message_hosted_content(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_channel_message_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_hosted_content_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_channel_message_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_message_hosted_content_value(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_message_hosted_content_value(
            team_id, channel_id, chat_message_id, chat_message_hosted_content_id, request_options=request_options
        )
        return _response.data

    async def update_channel_message_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = await self._raw_client.update_channel_message_hosted_content_value(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_hosted_content_id,
            request=request,
            request_options=request_options,
        )
        return _response.data

    async def delete_channel_message_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_channel_message_hosted_content_value(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_channel_message_hosted_content_value(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    async def count_channel_message_hosted_contents(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_channel_message_hosted_contents(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_channel_message_hosted_contents(
            team_id, channel_id, chat_message_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def set_reaction_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.set_reaction_channel_message(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_reaction_channel_message(
            team_id, channel_id, chat_message_id, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    async def soft_delete_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.soft_delete_channel_message(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.soft_delete_channel_message(
            team_id, channel_id, chat_message_id, request_options=request_options
        )
        return _response.data

    async def undo_soft_delete_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.undo_soft_delete_channel_message(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.undo_soft_delete_channel_message(
            team_id, channel_id, chat_message_id, request_options=request_options
        )
        return _response.data

    async def unset_reaction_channel_message(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.unset_reaction_channel_message(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unset_reaction_channel_message(
            team_id, channel_id, chat_message_id, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    async def list_channel_message_replies(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        List all the replies to a message in a channel of a team. This method lists only the replies of the specified message, if any. To get the message itself, call get channel message.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_channel_message_replies(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_channel_message_replies(
            team_id,
            channel_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new reply to a chatMessage in a specified channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_channel_message_reply(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_channel_message_reply(
            team_id,
            channel_id,
            chat_message_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve a single message or a message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_message_reply(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_message_reply(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def delete_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_channel_message_reply(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_channel_message_reply(
            team_id, channel_id, chat_message_id, chat_message_id1, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_channel_message_reply(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_channel_message_reply(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def list_channel_message_reply_hosted_contents(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_channel_message_reply_hosted_contents(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_channel_message_reply_hosted_contents(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_channel_message_reply_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_channel_message_reply_hosted_content(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_channel_message_reply_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_channel_message_reply_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_message_reply_hosted_content(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_message_reply_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def delete_channel_message_reply_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_channel_message_reply_hosted_content(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_channel_message_reply_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    async def update_channel_message_reply_hosted_content(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_channel_message_reply_hosted_content(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_channel_message_reply_hosted_content(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of chatMessageHostedContent objects from a message. This API only lists the hosted content objects. To get the content bytes, see get chatmessage hosted content.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_message_reply_hosted_content_value(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_message_reply_hosted_content_value(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            request_options=request_options,
        )
        return _response.data

    async def update_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = await self._raw_client.update_channel_message_reply_hosted_content_value(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            request=request,
            request_options=request_options,
        )
        return _response.data

    async def delete_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_channel_message_reply_hosted_content_value(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_channel_message_reply_hosted_content_value(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    async def count_channel_message_reply_hosted_contents(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_channel_message_reply_hosted_contents(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_channel_message_reply_hosted_contents(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            search=search,
            filter=filter,
            request_options=request_options,
        )
        return _response.data

    async def set_reaction_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.set_reaction_channel_message_reply(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_reaction_channel_message_reply(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            reaction_type=reaction_type,
            request_options=request_options,
        )
        return _response.data

    async def soft_delete_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.soft_delete_channel_message_reply(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.soft_delete_channel_message_reply(
            team_id, channel_id, chat_message_id, chat_message_id1, request_options=request_options
        )
        return _response.data

    async def undo_soft_delete_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.undo_soft_delete_channel_message_reply(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.undo_soft_delete_channel_message_reply(
            team_id, channel_id, chat_message_id, chat_message_id1, request_options=request_options
        )
        return _response.data

    async def unset_reaction_channel_message_reply(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.unset_reaction_channel_message_reply(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unset_reaction_channel_message_reply(
            team_id,
            channel_id,
            chat_message_id,
            chat_message_id1,
            reaction_type=reaction_type,
            request_options=request_options,
        )
        return _response.data

    async def count_channel_message_replies(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_channel_message_replies(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_channel_message_replies(
            team_id, channel_id, chat_message_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def get_channel_message_replies_delta(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_message_replies_delta(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_message_replies_delta(
            team_id,
            channel_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def reply_with_quote_channel_message_replies(
        self,
        team_id: str,
        channel_id: str,
        chat_message_id: str,
        *,
        reply_message: typing.Optional[ReplyWithQuoteRequestReplyMessage] = OMIT,
        message_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Reply with quote to a single chat message or multiple chat messages in a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        chat_message_id : str
            The unique identifier of chatMessage

        reply_message : typing.Optional[ReplyWithQuoteRequestReplyMessage]

        message_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.reply_with_quote_channel_message_replies(
                team_id="teamId",
                channel_id="channelId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reply_with_quote_channel_message_replies(
            team_id,
            channel_id,
            chat_message_id,
            reply_message=reply_message,
            message_ids=message_ids,
            request_options=request_options,
        )
        return _response.data

    async def count_channel_messages(
        self,
        team_id: str,
        channel_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_channel_messages(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_channel_messages(
            team_id, channel_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def get_channel_messages_delta(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_messages_delta(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_messages_delta(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def reply_with_quote_channel_messages(
        self,
        team_id: str,
        channel_id: str,
        *,
        reply_message: typing.Optional[ReplyWithQuoteRequestReplyMessage] = OMIT,
        message_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Reply with quote to a single chat message or multiple chat messages in a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        reply_message : typing.Optional[ReplyWithQuoteRequestReplyMessage]

        message_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.reply_with_quote_channel_messages(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reply_with_quote_channel_messages(
            team_id, channel_id, reply_message=reply_message, message_ids=message_ids, request_options=request_options
        )
        return _response.data

    async def list_channel_tabs(
        self,
        team_id: str,
        channel_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the list of tabs in the specified channel within a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_channel_tabs(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_channel_tabs(
            team_id,
            channel_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_channel_tab(
        self,
        team_id: str,
        channel_id: str,
        *,
        configuration: typing.Optional[TeamsTabConfiguration] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add (pin) a tab to the specified channel within a team. The app must be preinstalled in the team and have the configurableTabs property defined in the app manifest.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        configuration : typing.Optional[TeamsTabConfiguration]
            Container for custom settings applied to a tab. The tab is considered configured only once this property is set

        display_name : typing.Optional[str]
            Name of the tab

        web_url : typing.Optional[str]
            Deep link URL of the tab instance. Read-only

        odata_type : typing.Optional[str]

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_channel_tab(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_channel_tab(
            team_id,
            channel_id,
            configuration=configuration,
            display_name=display_name,
            web_url=web_url,
            odata_type=odata_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_channel_tab(
        self,
        team_id: str,
        channel_id: str,
        teams_tab_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the properties and relationships of the specified tab in a channel within a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        teams_tab_id : str
            The unique identifier of teamsTab

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_tab(
                team_id="teamId",
                channel_id="channelId",
                teams_tab_id="teamsTabId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_tab(
            team_id, channel_id, teams_tab_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_channel_tab(
        self,
        team_id: str,
        channel_id: str,
        teams_tab_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Removes (unpins) a tab from the specified channel within a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        teams_tab_id : str
            The unique identifier of teamsTab

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_channel_tab(
                team_id="teamId",
                channel_id="channelId",
                teams_tab_id="teamsTabId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_channel_tab(
            team_id, channel_id, teams_tab_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_channel_tab(
        self,
        team_id: str,
        channel_id: str,
        teams_tab_id: str,
        *,
        configuration: typing.Optional[TeamsTabConfiguration] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the properties of the specified tab.
        This API can be used to configure the content of the tab.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        teams_tab_id : str
            The unique identifier of teamsTab

        configuration : typing.Optional[TeamsTabConfiguration]
            Container for custom settings applied to a tab. The tab is considered configured only once this property is set

        display_name : typing.Optional[str]
            Name of the tab

        web_url : typing.Optional[str]
            Deep link URL of the tab instance. Read-only

        odata_type : typing.Optional[str]

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_channel_tab(
                team_id="teamId",
                channel_id="channelId",
                teams_tab_id="teamsTabId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_channel_tab(
            team_id,
            channel_id,
            teams_tab_id,
            configuration=configuration,
            display_name=display_name,
            web_url=web_url,
            odata_type=odata_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_channel_tab_teams_app(
        self,
        team_id: str,
        channel_id: str,
        teams_tab_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The application that is linked to the tab. This can't be changed after tab creation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        teams_tab_id : str
            The unique identifier of teamsTab

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_channel_tab_teams_app(
                team_id="teamId",
                channel_id="channelId",
                teams_tab_id="teamsTabId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_channel_tab_teams_app(
            team_id, channel_id, teams_tab_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def count_channel_tabs(
        self,
        team_id: str,
        channel_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_channel_tabs(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_channel_tabs(
            team_id, channel_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def count_channels(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_channels(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_channels(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def get_all_channel_messages(
        self,
        team_id: str,
        *,
        model: typing.Optional[str] = None,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve messages across all channels in a team, including text, audio, and video conversations. To learn more about how to use the Microsoft Teams export APIs to export content, see Export content with the Microsoft Teams export APIs.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        model : typing.Optional[str]
            The payment model for the API

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_all_channel_messages(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_channel_messages(
            team_id,
            model=model,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def get_all_retained_channel_messages(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get all retained messages across all channels in a team. To learn more about how to use the Microsoft Teams export APIs to export content, see Export content with the Microsoft Teams export APIs.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_all_retained_channel_messages(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_retained_channel_messages(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def list_incoming_channels(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of incoming channels (channels shared with a team).

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_incoming_channels(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_incoming_channels(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def get_incoming_channel(
        self,
        team_id: str,
        channel_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        List of channels shared with the team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        channel_id : str
            The unique identifier of channel

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_incoming_channel(
                team_id="teamId",
                channel_id="channelId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_incoming_channel(
            team_id, channel_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def count_incoming_channels(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_incoming_channels(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_incoming_channels(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def get_primary_channel(
        self,
        team_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the default channel, General, of a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel(
            team_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_primary_channel(
        self,
        team_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_primary_channel(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_primary_channel(
            team_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_primary_channel(
        self,
        team_id: str,
        *,
        summary: typing.Optional[ChannelSummary] = OMIT,
        membership_type: typing.Optional[ChannelMembershipType] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        original_created_date_time: typing.Optional[dt.datetime] = OMIT,
        migration_mode: typing.Optional[ChannelMigrationMode] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        layout_type: typing.Optional[ChannelLayoutType] = OMIT,
        is_favorite_by_default: typing.Optional[bool] = OMIT,
        email: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        summary : typing.Optional[ChannelSummary]
            Contains summary information about the channel, including number of owners, members, guests, and an indicator for members from other tenants. The summary property will only be returned if it is specified in the $select clause of the Get channel method

        membership_type : typing.Optional[ChannelMembershipType]
            The type of the channel. Can be set during creation and can't be changed. The possible values are: standard, private, unknownFutureValue, shared. The default value is standard. Use the Prefer: include-unknown-enum-members request header to get the following members in this evolvable enum: shared

        display_name : typing.Optional[str]
            Channel name as it will appear to the user in Microsoft Teams. The maximum length is 50 characters

        is_archived : typing.Optional[bool]
            Indicates whether the channel is archived. Read-only

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the channel was created

        description : typing.Optional[str]
            Optional textual description for the channel

        original_created_date_time : typing.Optional[dt.datetime]
            Timestamp of the original creation time for the channel. The value is null if the channel never entered migration mode

        migration_mode : typing.Optional[ChannelMigrationMode]
            Indicates whether a channel is in migration mode. This value is null for channels that never entered migration mode. The possible values are: inProgress, completed, unknownFutureValue

        web_url : typing.Optional[str]
            A hyperlink that will go to the channel in Microsoft Teams. This is the URL that you get when you right-click a channel in Microsoft Teams and select Get link to channel. This URL should be treated as an opaque blob, and not parsed. Read-only

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        layout_type : typing.Optional[ChannelLayoutType]
            The layout type of the channel. It can be set during creation and updated later. The possible values are: post, chat, unknownFutureValue. The default value is post. Channels with the post layout use a traditional post‑reply conversation format, and channels with the chat layout provide a chat‑like threading experience similar to group chats

        is_favorite_by_default : typing.Optional[bool]
            Indicates whether the channel should be marked as recommended for all members of the team to show in their channel list. Note: All recommended channels automatically show in the channels list for education and frontline worker users. The property can only be set programmatically via the Create team method. The default value is false

        email : typing.Optional[str]
            The email address for sending messages to the channel. Read-only

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_primary_channel(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_primary_channel(
            team_id,
            summary=summary,
            membership_type=membership_type,
            display_name=display_name,
            is_archived=is_archived,
            odata_type=odata_type,
            created_date_time=created_date_time,
            description=description,
            original_created_date_time=original_created_date_time,
            migration_mode=migration_mode,
            web_url=web_url,
            tenant_id=tenant_id,
            layout_type=layout_type,
            is_favorite_by_default=is_favorite_by_default,
            email=email,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def list_primary_channel_all_members(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of membership records associated with the channel, including both direct and indirect members of shared channels.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_primary_channel_all_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_primary_channel_all_members(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_primary_channel_all_member(
        self,
        team_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_primary_channel_all_member(
                team_id="teamId",
                odata_type="@odata.type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_primary_channel_all_member(
            team_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_primary_channel_all_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of membership records associated with the channel, including both direct and indirect members of shared channels.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_all_member(
                team_id="teamId",
                conversation_member_id="conversationMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_all_member(
            team_id, conversation_member_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_primary_channel_all_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_primary_channel_all_member(
                team_id="teamId",
                conversation_member_id="conversationMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_primary_channel_all_member(
            team_id, conversation_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_primary_channel_all_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_primary_channel_all_member(
                team_id="teamId",
                conversation_member_id="conversationMemberId",
                odata_type="@odata.type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_primary_channel_all_member(
            team_id,
            conversation_member_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def count_primary_channel_all_members(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_primary_channel_all_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_primary_channel_all_members(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def add_primary_channel_all_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.add_primary_channel_all_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_primary_channel_all_members(
            team_id, values=values, request_options=request_options
        )
        return _response.data

    async def remove_primary_channel_all_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.remove_primary_channel_all_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_primary_channel_all_members(
            team_id, values=values, request_options=request_options
        )
        return _response.data

    async def list_primary_channel_enabled_apps(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of enabled apps in the channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_primary_channel_enabled_apps(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_primary_channel_enabled_apps(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def get_primary_channel_enabled_app(
        self,
        team_id: str,
        teams_app_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of enabled apps in the channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_app_id : str
            The unique identifier of teamsApp

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_enabled_app(
                team_id="teamId",
                teams_app_id="teamsAppId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_enabled_app(
            team_id, teams_app_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def count_primary_channel_enabled_apps(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_primary_channel_enabled_apps(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_primary_channel_enabled_apps(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def get_primary_channel_files_folder(
        self,
        team_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Metadata for the location where the channel's files are stored.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_files_folder(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_files_folder(
            team_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def get_primary_channel_files_folder_content(
        self,
        team_id: str,
        *,
        format: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        format : typing.Optional[str]
            Format of the content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_files_folder_content(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_files_folder_content(
            team_id, format=format, request_options=request_options
        )
        return _response.data

    async def update_primary_channel_files_folder_content(
        self,
        team_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = await self._raw_client.update_primary_channel_files_folder_content(
            team_id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_primary_channel_files_folder_content(
        self,
        team_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The content stream, if the item represents a file.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_primary_channel_files_folder_content(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_primary_channel_files_folder_content(
            team_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def list_primary_channel_members(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of membership records associated with the channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_primary_channel_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_primary_channel_members(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_primary_channel_member(
        self,
        team_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_primary_channel_member(
                team_id="teamId",
                odata_type="@odata.type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_primary_channel_member(
            team_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_primary_channel_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of membership records associated with the channel.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_member(
                team_id="teamId",
                conversation_member_id="conversationMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_member(
            team_id, conversation_member_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_primary_channel_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_primary_channel_member(
                team_id="teamId",
                conversation_member_id="conversationMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_primary_channel_member(
            team_id, conversation_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_primary_channel_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        odata_type: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[typing.Optional[str]]] = OMIT,
        visible_history_start_date_time: typing.Optional[dt.datetime] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        conversation_member_id : str
            The unique identifier of conversationMember

        odata_type : str

        display_name : typing.Optional[str]
            The display name of the user

        roles : typing.Optional[typing.Sequence[typing.Optional[str]]]
            The roles for that user. This property contains more qualifiers only when relevant - for example, if the member has owner privileges, the roles property contains owner as one of the values. Similarly, if the member is an in-tenant guest, the roles property contains guest as one of the values. A basic member shouldn't have any values specified in the roles property. An Out-of-tenant external member is assigned the owner role

        visible_history_start_date_time : typing.Optional[dt.datetime]
            The timestamp denoting how far back a conversation's history is shared with the conversation member. This property is settable only for members of a chat

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_primary_channel_member(
                team_id="teamId",
                conversation_member_id="conversationMemberId",
                odata_type="@odata.type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_primary_channel_member(
            team_id,
            conversation_member_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def count_primary_channel_members(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_primary_channel_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_primary_channel_members(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def add_primary_channel_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Add multiple members in a single request to a team. The response provides details about which memberships could and couldn't be created.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.add_primary_channel_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_primary_channel_members(
            team_id, values=values, request_options=request_options
        )
        return _response.data

    async def remove_primary_channel_members(
        self,
        team_id: str,
        *,
        values: typing.Optional[typing.Sequence[ConversationMember]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove multiple members from a team in a single request. The response provides details about which memberships could and couldn't be removed.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        values : typing.Optional[typing.Sequence[ConversationMember]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.remove_primary_channel_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_primary_channel_members(
            team_id, values=values, request_options=request_options
        )
        return _response.data

    async def list_primary_channel_messages(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of all the messages in the channel. A navigation property. Nullable.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_primary_channel_messages(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_primary_channel_messages(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_primary_channel_message(
        self,
        team_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_primary_channel_message(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_primary_channel_message(
            team_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_primary_channel_message(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of all the messages in the channel. A navigation property. Nullable.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_message(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_message(
            team_id, chat_message_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_primary_channel_message(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_primary_channel_message(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_primary_channel_message(
            team_id, chat_message_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_primary_channel_message(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_primary_channel_message(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_primary_channel_message(
            team_id,
            chat_message_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def list_primary_channel_message_hosted_contents(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_primary_channel_message_hosted_contents(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_primary_channel_message_hosted_contents(
            team_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_primary_channel_message_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_primary_channel_message_hosted_content(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_primary_channel_message_hosted_content(
            team_id,
            chat_message_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_primary_channel_message_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_message_hosted_content(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_message_hosted_content(
            team_id,
            chat_message_id,
            chat_message_hosted_content_id,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def delete_primary_channel_message_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_primary_channel_message_hosted_content(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_primary_channel_message_hosted_content(
            team_id, chat_message_id, chat_message_hosted_content_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_primary_channel_message_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_primary_channel_message_hosted_content(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_primary_channel_message_hosted_content(
            team_id,
            chat_message_id,
            chat_message_hosted_content_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_primary_channel_message_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_message_hosted_content_value(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_message_hosted_content_value(
            team_id, chat_message_id, chat_message_hosted_content_id, request_options=request_options
        )
        return _response.data

    async def update_primary_channel_message_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = await self._raw_client.update_primary_channel_message_hosted_content_value(
            team_id, chat_message_id, chat_message_hosted_content_id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_primary_channel_message_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_primary_channel_message_hosted_content_value(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_primary_channel_message_hosted_content_value(
            team_id, chat_message_id, chat_message_hosted_content_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def count_primary_channel_message_hosted_contents(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_primary_channel_message_hosted_contents(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_primary_channel_message_hosted_contents(
            team_id, chat_message_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def set_reaction_primary_channel_message(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.set_reaction_primary_channel_message(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_reaction_primary_channel_message(
            team_id, chat_message_id, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    async def soft_delete_primary_channel_message(
        self, team_id: str, chat_message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.soft_delete_primary_channel_message(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.soft_delete_primary_channel_message(
            team_id, chat_message_id, request_options=request_options
        )
        return _response.data

    async def undo_soft_delete_primary_channel_message(
        self, team_id: str, chat_message_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.undo_soft_delete_primary_channel_message(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.undo_soft_delete_primary_channel_message(
            team_id, chat_message_id, request_options=request_options
        )
        return _response.data

    async def unset_reaction_primary_channel_message(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.unset_reaction_primary_channel_message(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unset_reaction_primary_channel_message(
            team_id, chat_message_id, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    async def list_primary_channel_message_replies(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Replies for a specified message. Supports $expand for channel messages.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_primary_channel_message_replies(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_primary_channel_message_replies(
            team_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_primary_channel_message_reply(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_primary_channel_message_reply(
            team_id,
            chat_message_id,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Replies for a specified message. Supports $expand for channel messages.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_message_reply(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_primary_channel_message_reply(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        summary: typing.Optional[str] = OMIT,
        attachments: typing.Optional[typing.Sequence[ChatMessageAttachment]] = OMIT,
        last_edited_date_time: typing.Optional[dt.datetime] = OMIT,
        last_modified_date_time: typing.Optional[dt.datetime] = OMIT,
        chat_id: typing.Optional[str] = OMIT,
        importance: typing.Optional[ChatMessageImportance] = OMIT,
        reply_to_id: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        deleted_date_time: typing.Optional[dt.datetime] = OMIT,
        policy_violation: typing.Optional[ChatMessagePolicyViolation] = OMIT,
        body: typing.Optional[ItemBody] = OMIT,
        locale: typing.Optional[str] = OMIT,
        channel_identity: typing.Optional[ChatMessageChannelIdentity] = OMIT,
        message_type: typing.Optional[ChatMessageType] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        mentions: typing.Optional[typing.Sequence[ChatMessageMention]] = OMIT,
        message_history: typing.Optional[typing.Sequence[ChatMessageHistoryItem]] = OMIT,
        etag: typing.Optional[str] = OMIT,
        from_: typing.Optional[ChatMessageFrom] = OMIT,
        reactions: typing.Optional[typing.Sequence[ChatMessageReaction]] = OMIT,
        event_detail: typing.Optional[ChatMessageEventDetail] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        summary : typing.Optional[str]
            Summary text of the chat message that could be used for push notifications and summary views or fall back views. Only applies to channel chat messages, not chat messages in a chat

        attachments : typing.Optional[typing.Sequence[ChatMessageAttachment]]
            References to attached objects like files, tabs, meetings etc

        last_edited_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when edits to the chat message were made. Triggers an 'Edited' flag in the Teams UI. If no edits are made the value is null

        last_modified_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp when the chat message is created (initial setting) or modified, including when a reaction is added or removed

        chat_id : typing.Optional[str]
            If the message was sent in a chat, represents the identity of the chat

        importance : typing.Optional[ChatMessageImportance]

        reply_to_id : typing.Optional[str]
            Read-only. ID of the parent chat message or root chat message of the thread. (Only applies to chat messages in channels, not chats.)

        subject : typing.Optional[str]
            The subject of the chat message, in plaintext

        odata_type : typing.Optional[str]

        created_date_time : typing.Optional[dt.datetime]
            Timestamp of when the chat message was created

        deleted_date_time : typing.Optional[dt.datetime]
            Read-only. Timestamp at which the chat message was deleted, or null if not deleted

        policy_violation : typing.Optional[ChatMessagePolicyViolation]
            Defines the properties of a policy violation set by a data loss prevention (DLP) application

        body : typing.Optional[ItemBody]

        locale : typing.Optional[str]
            Locale of the chat message set by the client. Always set to en-us

        channel_identity : typing.Optional[ChatMessageChannelIdentity]
            If the message was sent in a channel, represents identity of the channel

        message_type : typing.Optional[ChatMessageType]

        web_url : typing.Optional[str]
            Read-only. Link to the message in Microsoft Teams

        mentions : typing.Optional[typing.Sequence[ChatMessageMention]]
            List of entities mentioned in the chat message. Supported entities are: user, bot, team, channel, chat, and tag

        message_history : typing.Optional[typing.Sequence[ChatMessageHistoryItem]]
            List of activity history of a message item, including modification time and actions, such as reactionAdded, reactionRemoved, or reaction changes, on the message

        etag : typing.Optional[str]
            Read-only. Version number of the chat message

        from_ : typing.Optional[ChatMessageFrom]
            Details of the sender of the chat message. Can only be set during migration

        reactions : typing.Optional[typing.Sequence[ChatMessageReaction]]
            Reactions for this chat message (for example, Like)

        event_detail : typing.Optional[ChatMessageEventDetail]
            Read-only. If present, represents details of an event that happened in a chat, a channel, or a team, for example, adding new members. For event messages, the messageType property will be set to systemEventMessage

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_primary_channel_message_reply(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_primary_channel_message_reply(
            team_id,
            chat_message_id,
            chat_message_id1,
            summary=summary,
            attachments=attachments,
            last_edited_date_time=last_edited_date_time,
            last_modified_date_time=last_modified_date_time,
            chat_id=chat_id,
            importance=importance,
            reply_to_id=reply_to_id,
            subject=subject,
            odata_type=odata_type,
            created_date_time=created_date_time,
            deleted_date_time=deleted_date_time,
            policy_violation=policy_violation,
            body=body,
            locale=locale,
            channel_identity=channel_identity,
            message_type=message_type,
            web_url=web_url,
            mentions=mentions,
            message_history=message_history,
            etag=etag,
            from_=from_,
            reactions=reactions,
            event_detail=event_detail,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def list_primary_channel_message_reply_hosted_contents(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_primary_channel_message_reply_hosted_contents(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_primary_channel_message_reply_hosted_contents(
            team_id,
            chat_message_id,
            chat_message_id1,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_primary_channel_message_reply_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_primary_channel_message_reply_hosted_content(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_primary_channel_message_reply_hosted_content(
            team_id,
            chat_message_id,
            chat_message_id1,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_primary_channel_message_reply_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Content in a message hosted by Microsoft Teams - for example, images or code snippets.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_message_reply_hosted_content(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_message_reply_hosted_content(
            team_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def delete_primary_channel_message_reply_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_primary_channel_message_reply_hosted_content(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_primary_channel_message_reply_hosted_content(
            team_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    async def update_primary_channel_message_reply_hosted_content(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        odata_type: typing.Optional[str] = OMIT,
        content_bytes: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        odata_type : typing.Optional[str]

        content_bytes : typing.Optional[str]
            Write only. Bytes for the hosted content (such as images)

        content_type : typing.Optional[str]
            Write only. Content type. such as image/png, image/jpg

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_primary_channel_message_reply_hosted_content(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_primary_channel_message_reply_hosted_content(
            team_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            odata_type=odata_type,
            content_bytes=content_bytes,
            content_type=content_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_primary_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_message_reply_hosted_content_value(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_message_reply_hosted_content_value(
            team_id, chat_message_id, chat_message_id1, chat_message_hosted_content_id, request_options=request_options
        )
        return _response.data

    async def update_primary_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = await self._raw_client.update_primary_channel_message_reply_hosted_content_value(
            team_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            request=request,
            request_options=request_options,
        )
        return _response.data

    async def delete_primary_channel_message_reply_hosted_content_value(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        chat_message_hosted_content_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The unique identifier for an entity. Read-only.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        chat_message_hosted_content_id : str
            The unique identifier of chatMessageHostedContent

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_primary_channel_message_reply_hosted_content_value(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
                chat_message_hosted_content_id="chatMessageHostedContentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_primary_channel_message_reply_hosted_content_value(
            team_id,
            chat_message_id,
            chat_message_id1,
            chat_message_hosted_content_id,
            if_match=if_match,
            request_options=request_options,
        )
        return _response.data

    async def count_primary_channel_message_reply_hosted_contents(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_primary_channel_message_reply_hosted_contents(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_primary_channel_message_reply_hosted_contents(
            team_id, chat_message_id, chat_message_id1, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def set_reaction_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.set_reaction_primary_channel_message_reply(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_reaction_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    async def soft_delete_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.soft_delete_primary_channel_message_reply(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.soft_delete_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, request_options=request_options
        )
        return _response.data

    async def undo_soft_delete_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Undo soft deletion of a single chatMessage or a chat message reply in a channel or a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.undo_soft_delete_primary_channel_message_reply(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.undo_soft_delete_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, request_options=request_options
        )
        return _response.data

    async def unset_reaction_primary_channel_message_reply(
        self,
        team_id: str,
        chat_message_id: str,
        chat_message_id1: str,
        *,
        reaction_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        chat_message_id1 : str
            The unique identifier of chatMessage

        reaction_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.unset_reaction_primary_channel_message_reply(
                team_id="teamId",
                chat_message_id="chatMessageId",
                chat_message_id1="chatMessageId1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unset_reaction_primary_channel_message_reply(
            team_id, chat_message_id, chat_message_id1, reaction_type=reaction_type, request_options=request_options
        )
        return _response.data

    async def count_primary_channel_message_replies(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_primary_channel_message_replies(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_primary_channel_message_replies(
            team_id, chat_message_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def get_primary_channel_message_replies_delta(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_message_replies_delta(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_message_replies_delta(
            team_id,
            chat_message_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def reply_with_quote_primary_channel_message_replies(
        self,
        team_id: str,
        chat_message_id: str,
        *,
        reply_message: typing.Optional[ReplyWithQuoteRequestReplyMessage] = OMIT,
        message_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Reply with quote to a single chat message or multiple chat messages in a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        chat_message_id : str
            The unique identifier of chatMessage

        reply_message : typing.Optional[ReplyWithQuoteRequestReplyMessage]

        message_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.reply_with_quote_primary_channel_message_replies(
                team_id="teamId",
                chat_message_id="chatMessageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reply_with_quote_primary_channel_message_replies(
            team_id,
            chat_message_id,
            reply_message=reply_message,
            message_ids=message_ids,
            request_options=request_options,
        )
        return _response.data

    async def count_primary_channel_messages(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_primary_channel_messages(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_primary_channel_messages(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def get_primary_channel_messages_delta(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the list of messages from all chats in which a user is a participant, including one-on-one chats, group chats, and meeting chats. When you use delta query, you can get new or updated messages. To get the replies for a message, use the list message replies or the get message reply operations. A GET request with the delta function returns one of the following: State tokens are opaque to the client. To proceed with a round of change tracking, copy and apply the @odata.nextLink or @odata.deltaLink URL returned from the last GET request to the next delta function call. An @odata.deltaLink returned in a response signifies that the current round of change tracking is complete. You can save and use the @odata.deltaLink URL when you begin to retrieve more changes (messages changed or posted after you acquire @odata.deltaLink). For more information, see the delta query documentation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_messages_delta(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_messages_delta(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            select=select,
            orderby=orderby,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def reply_with_quote_primary_channel_messages(
        self,
        team_id: str,
        *,
        reply_message: typing.Optional[ReplyWithQuoteRequestReplyMessage] = OMIT,
        message_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Reply with quote to a single chat message or multiple chat messages in a chat.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        reply_message : typing.Optional[ReplyWithQuoteRequestReplyMessage]

        message_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.reply_with_quote_primary_channel_messages(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reply_with_quote_primary_channel_messages(
            team_id, reply_message=reply_message, message_ids=message_ids, request_options=request_options
        )
        return _response.data

    async def list_primary_channel_tabs(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of all the tabs in the channel. A navigation property.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.list_primary_channel_tabs(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_primary_channel_tabs(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_primary_channel_tab(
        self,
        team_id: str,
        *,
        configuration: typing.Optional[TeamsTabConfiguration] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        configuration : typing.Optional[TeamsTabConfiguration]
            Container for custom settings applied to a tab. The tab is considered configured only once this property is set

        display_name : typing.Optional[str]
            Name of the tab

        web_url : typing.Optional[str]
            Deep link URL of the tab instance. Read-only

        odata_type : typing.Optional[str]

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.create_primary_channel_tab(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_primary_channel_tab(
            team_id,
            configuration=configuration,
            display_name=display_name,
            web_url=web_url,
            odata_type=odata_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_primary_channel_tab(
        self,
        team_id: str,
        teams_tab_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        A collection of all the tabs in the channel. A navigation property.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_tab_id : str
            The unique identifier of teamsTab

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_tab(
                team_id="teamId",
                teams_tab_id="teamsTabId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_tab(
            team_id, teams_tab_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_primary_channel_tab(
        self,
        team_id: str,
        teams_tab_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_tab_id : str
            The unique identifier of teamsTab

        if_match : typing.Optional[str]
            ETag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.delete_primary_channel_tab(
                team_id="teamId",
                teams_tab_id="teamsTabId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_primary_channel_tab(
            team_id, teams_tab_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_primary_channel_tab(
        self,
        team_id: str,
        teams_tab_id: str,
        *,
        configuration: typing.Optional[TeamsTabConfiguration] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_tab_id : str
            The unique identifier of teamsTab

        configuration : typing.Optional[TeamsTabConfiguration]
            Container for custom settings applied to a tab. The tab is considered configured only once this property is set

        display_name : typing.Optional[str]
            Name of the tab

        web_url : typing.Optional[str]
            Deep link URL of the tab instance. Read-only

        odata_type : typing.Optional[str]

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.update_primary_channel_tab(
                team_id="teamId",
                teams_tab_id="teamsTabId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_primary_channel_tab(
            team_id,
            teams_tab_id,
            configuration=configuration,
            display_name=display_name,
            web_url=web_url,
            odata_type=odata_type,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_primary_channel_tab_teams_app(
        self,
        team_id: str,
        teams_tab_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The application that is linked to the tab. This can't be changed after tab creation.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teams_tab_id : str
            The unique identifier of teamsTab

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.get_primary_channel_tab_teams_app(
                team_id="teamId",
                teams_tab_id="teamsTabId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_primary_channel_tab_teams_app(
            team_id, teams_tab_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def count_primary_channel_tabs(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.teams_channel.count_primary_channel_tabs(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_primary_channel_tabs(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data
