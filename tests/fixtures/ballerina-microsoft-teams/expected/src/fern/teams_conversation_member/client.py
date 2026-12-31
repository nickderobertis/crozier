

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.conversation_member import ConversationMember
from .raw_client import AsyncRawTeamsConversationMemberClient, RawTeamsConversationMemberClient


OMIT = typing.cast(typing.Any, ...)


class TeamsConversationMemberClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTeamsConversationMemberClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTeamsConversationMemberClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTeamsConversationMemberClient
        """
        return self._raw_client

    def list_members(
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
        Get the conversationMember collection of a team. The membership IDs returned by the server must be treated as opaque strings. The client shouldn't try to parse or make assumptions about these resource IDs. In the future, membership results can include users from various tenants, as indicated in the response. Clients should avoid assuming that all members exclusively belong to the current tenant.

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
        client.teams_conversation_member.list_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.list_members(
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

    def create_member(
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
        Add a new conversationMember to a team.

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
        client.teams_conversation_member.create_member(
            team_id="teamId",
            odata_type="@odata.type",
        )
        """
        _response = self._raw_client.create_member(
            team_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a conversationMember from a team.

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
        client.teams_conversation_member.get_member(
            team_id="teamId",
            conversation_member_id="conversationMemberId",
        )
        """
        _response = self._raw_client.get_member(
            team_id, conversation_member_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove a conversationMember from a team.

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
        client.teams_conversation_member.delete_member(
            team_id="teamId",
            conversation_member_id="conversationMemberId",
        )
        """
        _response = self._raw_client.delete_member(
            team_id, conversation_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_member(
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
        Update the role of a conversationMember in a team.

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
        client.teams_conversation_member.update_member(
            team_id="teamId",
            conversation_member_id="conversationMemberId",
            odata_type="@odata.type",
        )
        """
        _response = self._raw_client.update_member(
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

    def count_members(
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
        client.teams_conversation_member.count_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.count_members(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def add_members(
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
        client.teams_conversation_member.add_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.add_members(team_id, values=values, request_options=request_options)
        return _response.data

    def remove_members(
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
        client.teams_conversation_member.remove_members(
            team_id="teamId",
        )
        """
        _response = self._raw_client.remove_members(team_id, values=values, request_options=request_options)
        return _response.data


class AsyncTeamsConversationMemberClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTeamsConversationMemberClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTeamsConversationMemberClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTeamsConversationMemberClient
        """
        return self._raw_client

    async def list_members(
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
        Get the conversationMember collection of a team. The membership IDs returned by the server must be treated as opaque strings. The client shouldn't try to parse or make assumptions about these resource IDs. In the future, membership results can include users from various tenants, as indicated in the response. Clients should avoid assuming that all members exclusively belong to the current tenant.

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
            await client.teams_conversation_member.list_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_members(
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

    async def create_member(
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
        Add a new conversationMember to a team.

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
            await client.teams_conversation_member.create_member(
                team_id="teamId",
                odata_type="@odata.type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_member(
            team_id,
            odata_type=odata_type,
            display_name=display_name,
            roles=roles,
            visible_history_start_date_time=visible_history_start_date_time,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a conversationMember from a team.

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
            await client.teams_conversation_member.get_member(
                team_id="teamId",
                conversation_member_id="conversationMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_member(
            team_id, conversation_member_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_member(
        self,
        team_id: str,
        conversation_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove a conversationMember from a team.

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
            await client.teams_conversation_member.delete_member(
                team_id="teamId",
                conversation_member_id="conversationMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_member(
            team_id, conversation_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_member(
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
        Update the role of a conversationMember in a team.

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
            await client.teams_conversation_member.update_member(
                team_id="teamId",
                conversation_member_id="conversationMemberId",
                odata_type="@odata.type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_member(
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

    async def count_members(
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
            await client.teams_conversation_member.count_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_members(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def add_members(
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
            await client.teams_conversation_member.add_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_members(team_id, values=values, request_options=request_options)
        return _response.data

    async def remove_members(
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
            await client.teams_conversation_member.remove_members(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_members(team_id, values=values, request_options=request_options)
        return _response.data
